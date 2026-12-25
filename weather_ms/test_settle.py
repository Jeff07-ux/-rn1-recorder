from datetime import datetime, timezone
import pytest
from weather_ms import settle as s

R = 'KORD 251551Z 26019G29KT 10SM FEW030 M04/M13 A2995 RMK AO2 PK WND 25029/1548 SLP152 T10441128 $'
U = lambda *a: datetime(*a, tzinfo=timezone.utc).timestamp()

def test_tenths_group_wins_over_the_body():
    assert s.tenths(R) == -44 and s.tenths('KORD 251551Z 18/12 A2995 RMK AO2 T01390133') == 139

def test_body_is_used_when_the_group_is_missing_or_broken():
    assert s.tenths('KORD 251551Z 10SM M11/M17 A2995 RMK AO2 SLP1') == -110
    assert s.tenths('KORD 251551Z 10SM 18/12 A2995') == 180 and s.tenths('KORD 251551Z 10SM M00/M02 A2995 RMK T0139013') == 0
    assert s.tenths('KORD 251551Z 10SM 07/ A2995 RMK AO2') == 70

def test_report_without_temperature_or_with_other_slashes_gives_none():
    assert s.tenths('KORD 251551Z 10SM R10/2400FT A2995 RMK AO2 PK WND 25029/1548') is None
    assert s.tenths('KORD 251551Z 1/2SM ///// A2995') is None

@pytest.mark.parametrize('c,f', [(183, 65), (178, 64), (190, 66), (-225, -8), (0, 32), (25, 37), (-175, 1), (-178, 0), (-186, -1)])
def test_fahrenheit_is_rounded_once_half_up(c, f):
    assert s.fahrenheit(c) == f

def test_brackets_of_old_and_new_wording():
    b = s.bracket
    assert b('Will the highest temperature in Miami be between 74°F and 75°F on December 22?') == (74, 75)
    assert b('Will the highest temperature in Miami be between 74-75°F on December 22?') == (74, 75)
    assert b('Will the highest temperature in Denver be 20°F or below on December 1?') == (None, 20)
    assert b('Will the highest temperature in Denver be -3°F or higher on December 1?') == (-3, None)
    assert b('Will the highest temperature in Denver be between -5--4°F on December 1?') == (-5, -4)
    with pytest.raises(ValueError): b('Will it rain?')

def test_brackets_must_cover_every_degree_once():
    ok = [(None, 69), (70, 71), (72, None)]; s.check_brackets(ok)
    for bad in ([(None, 69), (71, 72), (73, None)], [(None, 70), (70, 71), (72, None)], [(70, 71), (72, None)]):
        with pytest.raises(ValueError): s.check_brackets(bad)
    assert [s.inside(70, b) for b in ok] == [False, True, False] and s.inside(-40, ok[0]) and s.inside(120, ok[2])

def test_day_is_the_local_clock_day_with_daylight_saving():
    assert s.day('America/New_York', '2026-12-22') == (U(2026, 12, 22, 5), U(2026, 12, 23, 5))
    assert s.day('America/New_York', '2026-11-01') == (U(2026, 11, 1, 4), U(2026, 11, 2, 5))

def test_high_counts_only_the_local_day_and_the_last_version_of_a_report():
    z = 'America/Chicago'; T = lambda t, n: (t, f'KORD X 10/01 RMK T{n:04d}0000')
    reps = [T(U(2026, 12, 22, 5, 51), 300), T(U(2026, 12, 22, 6, 0), 100), T(U(2026, 12, 23, 5, 51), 150), T(U(2026, 12, 23, 6, 0), 300),
            T(U(2026, 12, 22, 12), 250), T(U(2026, 12, 22, 12), 90)]                       # the second noon report corrects the first
    assert s.high(reps, z, '2026-12-22') == (150, 3)
    assert s.high([], z, '2026-12-22') == (None, 0)

def test_events_before_23_october_are_refused():
    with pytest.raises(ValueError): s.require_current_rules('2026-10-22', s.RULE_MARK)
    with pytest.raises(ValueError): s.require_current_rules('2026-12-01', 'resolves by Weather Underground')
    s.require_current_rules('2026-10-23', 'x ' + s.RULE_MARK + ' y')
