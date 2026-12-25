"""The 11 US stations. Name in the event title: (station named in the rules text, time zone, Iowa Mesonet name)."""
E, C, M, P = 'America/New_York', 'America/Chicago', 'America/Denver', 'America/Los_Angeles'
US = {'Atlanta': ('KATL', E, 'ATL'), 'Austin': ('KAUS', C, 'AUS'), 'Chicago': ('KORD', C, 'ORD'), 'Dallas': ('KDAL', C, 'DAL'), 'Denver': ('KDEN', M, 'DEN'),
      'Houston': ('KHOU', C, 'HOU'), 'Los Angeles': ('KLAX', P, 'LAX'), 'Miami': ('KMIA', E, 'MIA'), 'NYC': ('KLGA', E, 'LGA'), 'San Francisco': ('KSFO', P, 'SFO'), 'Seattle': ('KSEA', P, 'SEA')}
# position of the station from aviationweather.gov, filled by fetch_rules.py into data/rules/stations.json
