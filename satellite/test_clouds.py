import io, math
import h5py, numpy as np
from satellite import clouds as c


def test_position_matches_the_example_of_the_official_goes_guide():
    x, y = c.angles(33.846162, -84.690932); assert abs(x + 0.024052) < 1e-5 and abs(y - 0.095340) < 1e-5
    la, lo = c.ground(np.array([-0.024052]), np.array([0.095340])); assert abs(la[0] - 33.846162) < 1e-3 and abs(lo[0] + 84.690932) < 1e-3


def test_only_files_public_before_the_decision_are_used():
    k = lambda e, p: f'ABI-L2-ACMC/2024/183/17/OR_ABI-L2-ACMC-M6_G16_s20241831700000_e2024183{e}_c2024183{p}.nc'
    K = [k('1703540', '1704300'), k('1748540', '1749300'), k('1753540', '1757590'), k('1758540', '1758300')]
    t = c.stamp("20241831800000"); assert c.pick(K, t) == (K[2], K[0]) and c.pick([K[3]], t) == (None, None) and c.pick([], t) == (None, None)


def test_earlier_picture_must_be_at_least_half_an_hour_older():
    k = lambda e: f'OR_ABI-L2-ACMC-M6_G16_s20241831700000_e2024183{e}_c2024183{e}.nc'
    assert c.pick([k('1740000'), k('1750000')], c.stamp('20241831800000')) == (k('1750000'), None)


def test_change_of_satellite():
    assert c.buckets('2024-07-01', 'east') == ['noaa-goes16'] and c.buckets('2026-07-01', 'east') == ['noaa-goes19'] and set(c.buckets('2025-04-07', 'east')) == {'noaa-goes16', 'noaa-goes19'}


def test_west_coast_uses_the_western_satellite():
    assert c.WEST == {'Los Angeles', 'San Francisco', 'Seattle'} and c.buckets('2022-07-01', 'west') == ['noaa-goes17'] and c.buckets('2024-07-01', 'west') == ['noaa-goes18'] and set(c.buckets('2023-01-08', 'west')) == {'noaa-goes17', 'noaa-goes18'}
    x, y = c.angles(37.6, -122.4, -137.0); la, lo = c.ground(np.array([x]), np.array([y]), -137.0); assert x > 0 and abs(la[0] - 37.6) < 1e-6 and abs(lo[0] + 122.4) < 1e-6


def grid(): return c.xy(2500, 5.6e-05, -0.101332), c.xy(1500, -5.6e-05, 0.128212)


def test_zones_have_the_right_side_and_distance():
    x, y = grid(); Z = c.zones(39.84657, -104.65623, x, y); la, lo = c.ground(x[Z['col']], y[Z['row']])
    north = Z['in']['n1']; assert north.any() and (la[north] > 39.84657).all(); west = Z['in']['w2']; assert west.any() and (lo[west] < -104.65623).all()
    assert Z['in']['r10'].sum() < Z['in']['r30'].sum() < Z['in']['r100'].sum() and set(Z['in']) == set(c.ZONES)


def test_every_city_is_inside_the_picture():
    for n, (la, lo) in c.CITIES.items():
        w = n in c.WEST; x, y = (c.xy(2500, 5.6e-05, -0.069972), grid()[1]) if w else grid(); assert all(k.sum() >= 5 for k in c.zones(la, lo, x, y, -137.0 if w else -75.0)['in'].values()), n


def test_cloud_share_and_thickness_with_missing_pixels():
    I = dict(r10=np.array([1, 1, 1, 1, 0, 0], bool)); mask = np.array([1, 0, 1, 255, 1, 1]); cod = np.array([20., np.nan, np.nan, np.nan, 5., 5.])
    assert c.share(mask, I) == {'r10': round(2 / 3, 3)} and c.thick(cod, mask, I) == {'r10': 10.}
    assert math.isnan(c.share(np.full(6, 255), I)['r10'])


def test_old_signed_and_new_unsigned_files_read_the_same():
    def f(kind, v, fill):
        b = io.BytesIO(); h = h5py.File(b, 'w'); d = h.create_dataset('COD', data=np.array(v, kind)); d.attrs['_FillValue'] = np.array([fill], kind); d.attrs['scale_factor'] = np.array([.5], 'f4'); d.attrs['add_offset'] = np.array([0.], 'f4')
        h.close(); return h5py.File(io.BytesIO(b.getvalue()))['COD']
    a = c.numbers(f('i2', [[10, -1, -2]], -1), slice(0, 1), slice(0, 3)); b = c.numbers(f('u2', [[10, 65535, 65534]], 65535), slice(0, 1), slice(0, 3)); assert np.array_equal(a, b, equal_nan=True) and a[0, 0] == 5 and np.isnan(a[0, 1])


def test_thickness_is_unknown_when_most_cloudy_pixels_have_none():
    I = dict(r10=np.ones(10, bool)); mask = np.array([0] * 6 + [1] * 4); cod = np.full(10, np.nan); assert math.isnan(c.thick(cod, mask, I)['r10'])
    cod[6:9] = 9; assert c.thick(cod, mask, I) == {'r10': 3.}
