
# ══════════════════════════════════════════════════════════
# 국가-도시 드롭박스용 DB (프론트엔드 연동)
# JSON: city_timezone_db.json 파일과 동기화됨
# ══════════════════════════════════════════════════════════
COUNTRY_CITY_DB = {'South Korea': [{'name': 'Seoul', 'timezone': 'Asia/Seoul', 'longitude': 126.98}, {'name': 'Busan', 'timezone': 'Asia/Seoul', 'longitude': 129.07}, {'name': 'Incheon', 'timezone': 'Asia/Seoul', 'longitude': 126.7}, {'name': 'Daegu', 'timezone': 'Asia/Seoul', 'longitude': 128.6}, {'name': 'Daejeon', 'timezone': 'Asia/Seoul', 'longitude': 127.38}, {'name': 'Gwangju', 'timezone': 'Asia/Seoul', 'longitude': 126.85}, {'name': 'Ulsan', 'timezone': 'Asia/Seoul', 'longitude': 129.31}, {'name': 'Suwon', 'timezone': 'Asia/Seoul', 'longitude': 127.02}, {'name': 'Changwon', 'timezone': 'Asia/Seoul', 'longitude': 128.68}, {'name': 'Jeju', 'timezone': 'Asia/Seoul', 'longitude': 126.53}], 'Japan': [{'name': 'Tokyo', 'timezone': 'Asia/Tokyo', 'longitude': 139.69}, {'name': 'Osaka', 'timezone': 'Asia/Tokyo', 'longitude': 135.5}, {'name': 'Yokohama', 'timezone': 'Asia/Tokyo', 'longitude': 139.64}, {'name': 'Nagoya', 'timezone': 'Asia/Tokyo', 'longitude': 136.91}, {'name': 'Sapporo', 'timezone': 'Asia/Tokyo', 'longitude': 141.35}, {'name': 'Fukuoka', 'timezone': 'Asia/Tokyo', 'longitude': 130.4}, {'name': 'Kobe', 'timezone': 'Asia/Tokyo', 'longitude': 135.19}, {'name': 'Kyoto', 'timezone': 'Asia/Tokyo', 'longitude': 135.77}, {'name': 'Hiroshima', 'timezone': 'Asia/Tokyo', 'longitude': 132.46}, {'name': 'Sendai', 'timezone': 'Asia/Tokyo', 'longitude': 140.87}, {'name': 'Naha (Okinawa)', 'timezone': 'Asia/Tokyo', 'longitude': 127.68}], 'China': [{'name': 'Beijing', 'timezone': 'Asia/Shanghai', 'longitude': 116.4}, {'name': 'Shanghai', 'timezone': 'Asia/Shanghai', 'longitude': 121.47}, {'name': 'Guangzhou', 'timezone': 'Asia/Shanghai', 'longitude': 113.26}, {'name': 'Shenzhen', 'timezone': 'Asia/Shanghai', 'longitude': 114.06}, {'name': 'Chengdu', 'timezone': 'Asia/Shanghai', 'longitude': 104.07}, {'name': 'Chongqing', 'timezone': 'Asia/Shanghai', 'longitude': 106.55}, {'name': 'Wuhan', 'timezone': 'Asia/Shanghai', 'longitude': 114.31}, {'name': 'Nanjing', 'timezone': 'Asia/Shanghai', 'longitude': 118.8}, {'name': 'Hangzhou', 'timezone': 'Asia/Shanghai', 'longitude': 120.15}, {'name': "Xi'an", 'timezone': 'Asia/Shanghai', 'longitude': 108.93}, {'name': 'Harbin', 'timezone': 'Asia/Shanghai', 'longitude': 126.65}, {'name': 'Kunming', 'timezone': 'Asia/Shanghai', 'longitude': 102.83}, {'name': 'Urumqi', 'timezone': 'Asia/Shanghai', 'longitude': 87.62}], 'Hong Kong': [{'name': 'Hong Kong', 'timezone': 'Asia/Hong_Kong', 'longitude': 114.17}], 'Macau': [{'name': 'Macau', 'timezone': 'Asia/Macau', 'longitude': 113.55}], 'Taiwan': [{'name': 'Taipei', 'timezone': 'Asia/Taipei', 'longitude': 121.55}, {'name': 'Kaohsiung', 'timezone': 'Asia/Taipei', 'longitude': 120.3}, {'name': 'Taichung', 'timezone': 'Asia/Taipei', 'longitude': 120.68}], 'Russia': [{'name': 'Moscow', 'timezone': 'Europe/Moscow', 'longitude': 37.62}, {'name': 'Saint Petersburg', 'timezone': 'Europe/Moscow', 'longitude': 30.32}, {'name': 'Yekaterinburg', 'timezone': 'Asia/Yekaterinburg', 'longitude': 60.6}, {'name': 'Novosibirsk', 'timezone': 'Asia/Novosibirsk', 'longitude': 82.93}, {'name': 'Khabarovsk', 'timezone': 'Asia/Vladivostok', 'longitude': 135.07}, {'name': 'Vladivostok', 'timezone': 'Asia/Vladivostok', 'longitude': 131.88}], 'Singapore': [{'name': 'Singapore', 'timezone': 'Asia/Singapore', 'longitude': 103.82}], 'Thailand': [{'name': 'Bangkok', 'timezone': 'Asia/Bangkok', 'longitude': 100.52}, {'name': 'Chiang Mai', 'timezone': 'Asia/Bangkok', 'longitude': 98.98}, {'name': 'Phuket', 'timezone': 'Asia/Bangkok', 'longitude': 98.39}], 'Indonesia': [{'name': 'Jakarta (WIB, UTC+7)', 'timezone': 'Asia/Jakarta', 'longitude': 106.84}, {'name': 'Bali (WITA, UTC+8)', 'timezone': 'Asia/Makassar', 'longitude': 115.22}, {'name': 'Surabaya (WITA, UTC+8)', 'timezone': 'Asia/Makassar', 'longitude': 112.74}, {'name': 'Medan', 'timezone': 'Asia/Jakarta', 'longitude': 98.67}, {'name': 'Manado (WIT, UTC+9)', 'timezone': 'Asia/Jayapura', 'longitude': 124.84}], 'Vietnam': [{'name': 'Hanoi', 'timezone': 'Asia/Ho_Chi_Minh', 'longitude': 105.85}, {'name': 'Ho Chi Minh City', 'timezone': 'Asia/Ho_Chi_Minh', 'longitude': 106.66}, {'name': 'Da Nang', 'timezone': 'Asia/Ho_Chi_Minh', 'longitude': 108.22}], 'Philippines': [{'name': 'Manila', 'timezone': 'Asia/Manila', 'longitude': 120.98}, {'name': 'Cebu', 'timezone': 'Asia/Manila', 'longitude': 123.89}, {'name': 'Davao', 'timezone': 'Asia/Manila', 'longitude': 125.61}], 'Malaysia': [{'name': 'Kuala Lumpur', 'timezone': 'Asia/Kuala_Lumpur', 'longitude': 101.69}, {'name': 'Kota Kinabalu', 'timezone': 'Asia/Kuching', 'longitude': 116.07}, {'name': 'Johor Bahru', 'timezone': 'Asia/Kuala_Lumpur', 'longitude': 103.75}], 'Myanmar': [{'name': 'Yangon', 'timezone': 'Asia/Yangon', 'longitude': 96.17}, {'name': 'Mandalay', 'timezone': 'Asia/Yangon', 'longitude': 96.08}], 'Cambodia': [{'name': 'Phnom Penh', 'timezone': 'Asia/Phnom_Penh', 'longitude': 104.92}, {'name': 'Siem Reap', 'timezone': 'Asia/Phnom_Penh', 'longitude': 103.86}], 'Laos': [{'name': 'Vientiane', 'timezone': 'Asia/Vientiane', 'longitude': 102.63}], 'Bangladesh': [{'name': 'Dhaka', 'timezone': 'Asia/Dhaka', 'longitude': 90.41}, {'name': 'Chittagong', 'timezone': 'Asia/Dhaka', 'longitude': 91.83}], 'India': [{'name': 'New Delhi', 'timezone': 'Asia/Kolkata', 'longitude': 77.21}, {'name': 'Mumbai', 'timezone': 'Asia/Kolkata', 'longitude': 72.88}, {'name': 'Bangalore', 'timezone': 'Asia/Kolkata', 'longitude': 77.59}, {'name': 'Kolkata', 'timezone': 'Asia/Kolkata', 'longitude': 88.37}, {'name': 'Hyderabad', 'timezone': 'Asia/Kolkata', 'longitude': 78.47}, {'name': 'Chennai', 'timezone': 'Asia/Kolkata', 'longitude': 80.27}, {'name': 'Ahmedabad', 'timezone': 'Asia/Kolkata', 'longitude': 72.59}, {'name': 'Pune', 'timezone': 'Asia/Kolkata', 'longitude': 73.86}], 'Nepal': [{'name': 'Kathmandu', 'timezone': 'Asia/Kathmandu', 'longitude': 85.32}], 'Sri Lanka': [{'name': 'Colombo', 'timezone': 'Asia/Colombo', 'longitude': 79.86}], 'Pakistan': [{'name': 'Karachi', 'timezone': 'Asia/Karachi', 'longitude': 67.01}, {'name': 'Islamabad', 'timezone': 'Asia/Karachi', 'longitude': 73.05}, {'name': 'Lahore', 'timezone': 'Asia/Karachi', 'longitude': 74.34}], 'United Arab Emirates': [{'name': 'Dubai', 'timezone': 'Asia/Dubai', 'longitude': 55.3}, {'name': 'Abu Dhabi', 'timezone': 'Asia/Dubai', 'longitude': 54.37}], 'Saudi Arabia': [{'name': 'Riyadh', 'timezone': 'Asia/Riyadh', 'longitude': 46.72}, {'name': 'Jeddah', 'timezone': 'Asia/Riyadh', 'longitude': 39.19}, {'name': 'Mecca', 'timezone': 'Asia/Riyadh', 'longitude': 39.83}], 'Qatar': [{'name': 'Doha', 'timezone': 'Asia/Qatar', 'longitude': 51.53}], 'Kuwait': [{'name': 'Kuwait City', 'timezone': 'Asia/Kuwait', 'longitude': 47.98}], 'Iran': [{'name': 'Tehran', 'timezone': 'Asia/Tehran', 'longitude': 51.42}, {'name': 'Isfahan', 'timezone': 'Asia/Tehran', 'longitude': 51.68}], 'Turkey': [{'name': 'Istanbul', 'timezone': 'Europe/Istanbul', 'longitude': 28.98}, {'name': 'Ankara', 'timezone': 'Europe/Istanbul', 'longitude': 32.86}, {'name': 'Izmir', 'timezone': 'Europe/Istanbul', 'longitude': 27.14}], 'Kazakhstan': [{'name': 'Almaty', 'timezone': 'Asia/Almaty', 'longitude': 76.95}, {'name': 'Astana', 'timezone': 'Asia/Almaty', 'longitude': 71.45}, {'name': 'Shymkent', 'timezone': 'Asia/Tashkent', 'longitude': 69.6}, {'name': 'Aktau', 'timezone': 'Asia/Aqtau', 'longitude': 51.18}, {'name': 'Aktobe', 'timezone': 'Asia/Aqtobe', 'longitude': 57.21}, {'name': 'Atyrau', 'timezone': 'Asia/Atyrau', 'longitude': 51.88}, {'name': 'Oral', 'timezone': 'Asia/Oral', 'longitude': 51.37}, {'name': 'Kyzylorda', 'timezone': 'Asia/Qyzylorda', 'longitude': 65.51}], 'Uzbekistan': [{'name': 'Tashkent', 'timezone': 'Asia/Tashkent', 'longitude': 69.24}, {'name': 'Samarkand', 'timezone': 'Asia/Samarkand', 'longitude': 66.97}, {'name': 'Bukhara', 'timezone': 'Asia/Samarkand', 'longitude': 64.42}, {'name': 'Namangan', 'timezone': 'Asia/Tashkent', 'longitude': 71.67}, {'name': 'Andijan', 'timezone': 'Asia/Tashkent', 'longitude': 72.34}], 'Kyrgyzstan': [{'name': 'Bishkek', 'timezone': 'Asia/Bishkek', 'longitude': 74.59}, {'name': 'Osh', 'timezone': 'Asia/Bishkek', 'longitude': 72.8}], 'Tajikistan': [{'name': 'Dushanbe', 'timezone': 'Asia/Dushanbe', 'longitude': 68.78}, {'name': 'Khujand', 'timezone': 'Asia/Dushanbe', 'longitude': 69.62}], 'Turkmenistan': [{'name': 'Ashgabat', 'timezone': 'Asia/Ashgabat', 'longitude': 58.38}, {'name': 'Turkmenabat', 'timezone': 'Asia/Ashgabat', 'longitude': 63.58}], 'Afghanistan': [{'name': 'Kabul', 'timezone': 'Asia/Kabul', 'longitude': 69.18}, {'name': 'Herat', 'timezone': 'Asia/Kabul', 'longitude': 62.2}, {'name': 'Kandahar', 'timezone': 'Asia/Kabul', 'longitude': 65.71}, {'name': 'Mazar-i-Sharif', 'timezone': 'Asia/Kabul', 'longitude': 67.11}], 'Azerbaijan': [{'name': 'Baku', 'timezone': 'Asia/Baku', 'longitude': 49.87}, {'name': 'Ganja', 'timezone': 'Asia/Baku', 'longitude': 46.36}], 'Georgia': [{'name': 'Tbilisi', 'timezone': 'Asia/Tbilisi', 'longitude': 44.83}, {'name': 'Batumi', 'timezone': 'Asia/Tbilisi', 'longitude': 41.63}], 'Armenia': [{'name': 'Yerevan', 'timezone': 'Asia/Yerevan', 'longitude': 44.51}], 'Mongolia': [{'name': 'Ulaanbaatar', 'timezone': 'Asia/Ulaanbaatar', 'longitude': 106.92}, {'name': 'Darkhan', 'timezone': 'Asia/Ulaanbaatar', 'longitude': 105.92}, {'name': 'Erdenet', 'timezone': 'Asia/Ulaanbaatar', 'longitude': 104.08}, {'name': 'Khovd', 'timezone': 'Asia/Hovd', 'longitude': 91.64}], 'Egypt': [{'name': 'Cairo', 'timezone': 'Africa/Cairo', 'longitude': 31.25}, {'name': 'Alexandria', 'timezone': 'Africa/Cairo', 'longitude': 29.92}], 'South Africa': [{'name': 'Johannesburg', 'timezone': 'Africa/Johannesburg', 'longitude': 28.04}, {'name': 'Cape Town', 'timezone': 'Africa/Johannesburg', 'longitude': 18.42}, {'name': 'Durban', 'timezone': 'Africa/Johannesburg', 'longitude': 31.02}], 'Kenya': [{'name': 'Nairobi', 'timezone': 'Africa/Nairobi', 'longitude': 36.82}], 'Nigeria': [{'name': 'Lagos', 'timezone': 'Africa/Lagos', 'longitude': 3.39}, {'name': 'Abuja', 'timezone': 'Africa/Lagos', 'longitude': 7.49}], 'Morocco': [{'name': 'Casablanca', 'timezone': 'Africa/Casablanca', 'longitude': -7.59}, {'name': 'Marrakech', 'timezone': 'Africa/Casablanca', 'longitude': -8.01}, {'name': 'Rabat', 'timezone': 'Africa/Casablanca', 'longitude': -6.85}], 'Ethiopia': [{'name': 'Addis Ababa', 'timezone': 'Africa/Addis_Ababa', 'longitude': 38.74}], 'Ghana': [{'name': 'Accra', 'timezone': 'Africa/Accra', 'longitude': 0.0}], 'United Kingdom': [{'name': 'London', 'timezone': 'Europe/London', 'longitude': -0.13}, {'name': 'Manchester', 'timezone': 'Europe/London', 'longitude': -2.24}, {'name': 'Birmingham', 'timezone': 'Europe/London', 'longitude': -1.9}, {'name': 'Edinburgh', 'timezone': 'Europe/London', 'longitude': -3.19}], 'Ireland': [{'name': 'Dublin', 'timezone': 'Europe/Dublin', 'longitude': -6.26}, {'name': 'Cork', 'timezone': 'Europe/Dublin', 'longitude': -8.47}], 'Portugal': [{'name': 'Lisbon', 'timezone': 'Europe/Lisbon', 'longitude': -9.14}, {'name': 'Porto', 'timezone': 'Europe/Lisbon', 'longitude': -8.61}], 'Spain': [{'name': 'Madrid', 'timezone': 'Europe/Madrid', 'longitude': -3.7}, {'name': 'Barcelona', 'timezone': 'Europe/Madrid', 'longitude': 2.17}, {'name': 'Valencia', 'timezone': 'Europe/Madrid', 'longitude': -0.38}, {'name': 'Seville', 'timezone': 'Europe/Madrid', 'longitude': -5.99}], 'France': [{'name': 'Paris', 'timezone': 'Europe/Paris', 'longitude': 2.35}, {'name': 'Lyon', 'timezone': 'Europe/Paris', 'longitude': 4.83}, {'name': 'Marseille', 'timezone': 'Europe/Paris', 'longitude': 5.37}, {'name': 'Nice', 'timezone': 'Europe/Paris', 'longitude': 7.27}], 'Belgium': [{'name': 'Brussels', 'timezone': 'Europe/Brussels', 'longitude': 4.35}, {'name': 'Antwerp', 'timezone': 'Europe/Brussels', 'longitude': 4.4}], 'Netherlands': [{'name': 'Amsterdam', 'timezone': 'Europe/Amsterdam', 'longitude': 4.9}, {'name': 'Rotterdam', 'timezone': 'Europe/Amsterdam', 'longitude': 4.48}, {'name': 'The Hague', 'timezone': 'Europe/Amsterdam', 'longitude': 4.3}], 'Germany': [{'name': 'Berlin', 'timezone': 'Europe/Berlin', 'longitude': 13.41}, {'name': 'Hamburg', 'timezone': 'Europe/Berlin', 'longitude': 10.0}, {'name': 'Munich', 'timezone': 'Europe/Berlin', 'longitude': 11.58}, {'name': 'Frankfurt', 'timezone': 'Europe/Berlin', 'longitude': 8.68}, {'name': 'Cologne', 'timezone': 'Europe/Berlin', 'longitude': 6.96}, {'name': 'Dusseldorf', 'timezone': 'Europe/Berlin', 'longitude': 6.77}], 'Switzerland': [{'name': 'Zurich', 'timezone': 'Europe/Zurich', 'longitude': 8.55}, {'name': 'Geneva', 'timezone': 'Europe/Zurich', 'longitude': 6.15}, {'name': 'Basel', 'timezone': 'Europe/Zurich', 'longitude': 7.59}], 'Austria': [{'name': 'Vienna', 'timezone': 'Europe/Vienna', 'longitude': 16.37}, {'name': 'Salzburg', 'timezone': 'Europe/Vienna', 'longitude': 13.05}], 'Czech Republic': [{'name': 'Prague', 'timezone': 'Europe/Prague', 'longitude': 14.42}, {'name': 'Brno', 'timezone': 'Europe/Prague', 'longitude': 16.61}], 'Poland': [{'name': 'Warsaw', 'timezone': 'Europe/Warsaw', 'longitude': 21.01}, {'name': 'Krakow', 'timezone': 'Europe/Warsaw', 'longitude': 19.94}], 'Hungary': [{'name': 'Budapest', 'timezone': 'Europe/Budapest', 'longitude': 19.04}], 'Italy': [{'name': 'Rome', 'timezone': 'Europe/Rome', 'longitude': 12.5}, {'name': 'Milan', 'timezone': 'Europe/Rome', 'longitude': 9.19}, {'name': 'Naples', 'timezone': 'Europe/Rome', 'longitude': 14.27}, {'name': 'Turin', 'timezone': 'Europe/Rome', 'longitude': 7.68}, {'name': 'Venice', 'timezone': 'Europe/Rome', 'longitude': 12.32}], 'Sweden': [{'name': 'Stockholm', 'timezone': 'Europe/Stockholm', 'longitude': 18.07}, {'name': 'Gothenburg', 'timezone': 'Europe/Stockholm', 'longitude': 11.97}], 'Denmark': [{'name': 'Copenhagen', 'timezone': 'Europe/Copenhagen', 'longitude': 12.57}], 'Norway': [{'name': 'Oslo', 'timezone': 'Europe/Oslo', 'longitude': 10.75}, {'name': 'Bergen', 'timezone': 'Europe/Oslo', 'longitude': 5.32}], 'Finland': [{'name': 'Helsinki', 'timezone': 'Europe/Helsinki', 'longitude': 24.94}, {'name': 'Tampere', 'timezone': 'Europe/Helsinki', 'longitude': 23.76}], 'Greece': [{'name': 'Athens', 'timezone': 'Europe/Athens', 'longitude': 23.73}, {'name': 'Thessaloniki', 'timezone': 'Europe/Athens', 'longitude': 22.94}], 'Romania': [{'name': 'Bucharest', 'timezone': 'Europe/Bucharest', 'longitude': 26.1}, {'name': 'Cluj-Napoca', 'timezone': 'Europe/Bucharest', 'longitude': 23.59}], 'Bulgaria': [{'name': 'Sofia', 'timezone': 'Europe/Sofia', 'longitude': 23.32}, {'name': 'Varna', 'timezone': 'Europe/Sofia', 'longitude': 27.91}], 'Ukraine': [{'name': 'Kyiv', 'timezone': 'Europe/Kyiv', 'longitude': 30.52}, {'name': 'Kharkiv', 'timezone': 'Europe/Kyiv', 'longitude': 36.23}, {'name': 'Odessa', 'timezone': 'Europe/Kyiv', 'longitude': 30.74}, {'name': 'Lviv', 'timezone': 'Europe/Kyiv', 'longitude': 24.03}], 'United States': [{'name': 'New York (ET)', 'timezone': 'America/New_York', 'longitude': -74.01}, {'name': 'Washington DC (ET)', 'timezone': 'America/New_York', 'longitude': -77.04}, {'name': 'Boston (ET)', 'timezone': 'America/New_York', 'longitude': -71.06}, {'name': 'Miami (ET)', 'timezone': 'America/New_York', 'longitude': -80.19}, {'name': 'Atlanta (ET)', 'timezone': 'America/New_York', 'longitude': -84.39}, {'name': 'Philadelphia (ET)', 'timezone': 'America/New_York', 'longitude': -75.16}, {'name': 'Chicago (CT)', 'timezone': 'America/Chicago', 'longitude': -87.63}, {'name': 'Dallas (CT)', 'timezone': 'America/Chicago', 'longitude': -96.8}, {'name': 'Houston (CT)', 'timezone': 'America/Chicago', 'longitude': -95.37}, {'name': 'Minneapolis (CT)', 'timezone': 'America/Chicago', 'longitude': -93.27}, {'name': 'New Orleans (CT)', 'timezone': 'America/Chicago', 'longitude': -90.07}, {'name': 'Denver (MT)', 'timezone': 'America/Denver', 'longitude': -104.99}, {'name': 'Salt Lake City (MT)', 'timezone': 'America/Denver', 'longitude': -111.89}, {'name': 'Phoenix (no DST)', 'timezone': 'America/Phoenix', 'longitude': -112.07}, {'name': 'Los Angeles (PT)', 'timezone': 'America/Los_Angeles', 'longitude': -118.24}, {'name': 'San Francisco (PT)', 'timezone': 'America/Los_Angeles', 'longitude': -122.42}, {'name': 'Seattle (PT)', 'timezone': 'America/Los_Angeles', 'longitude': -122.33}, {'name': 'Las Vegas (PT)', 'timezone': 'America/Los_Angeles', 'longitude': -115.14}, {'name': 'Portland (PT)', 'timezone': 'America/Los_Angeles', 'longitude': -122.68}, {'name': 'San Diego (PT)', 'timezone': 'America/Los_Angeles', 'longitude': -117.16}, {'name': 'Anchorage (AKT)', 'timezone': 'America/Anchorage', 'longitude': -149.9}, {'name': 'Honolulu (HAT)', 'timezone': 'Pacific/Honolulu', 'longitude': -157.83}, {'name': 'San Juan (AT)', 'timezone': 'America/Puerto_Rico', 'longitude': -66.11}], 'Canada': [{'name': 'Toronto (ET)', 'timezone': 'America/Toronto', 'longitude': -79.38}, {'name': 'Ottawa (ET)', 'timezone': 'America/Toronto', 'longitude': -75.69}, {'name': 'Montreal (ET)', 'timezone': 'America/Toronto', 'longitude': -73.57}, {'name': 'Vancouver (PT)', 'timezone': 'America/Vancouver', 'longitude': -123.12}, {'name': 'Calgary (MT)', 'timezone': 'America/Edmonton', 'longitude': -114.07}, {'name': 'Edmonton (MT)', 'timezone': 'America/Edmonton', 'longitude': -113.49}, {'name': 'Winnipeg (CT)', 'timezone': 'America/Winnipeg', 'longitude': -97.14}, {'name': 'Halifax (AT)', 'timezone': 'America/Halifax', 'longitude': -63.57}, {'name': "St. John's (NT)", 'timezone': 'America/St_Johns', 'longitude': -52.71}], 'Mexico': [{'name': 'Mexico City (CT)', 'timezone': 'America/Mexico_City', 'longitude': -99.13}, {'name': 'Guadalajara (CT)', 'timezone': 'America/Mexico_City', 'longitude': -103.35}, {'name': 'Monterrey (CT)', 'timezone': 'America/Monterrey', 'longitude': -100.32}, {'name': 'Tijuana (PT)', 'timezone': 'America/Tijuana', 'longitude': -117.03}, {'name': 'Cancun (ET)', 'timezone': 'America/Cancun', 'longitude': -86.85}], 'Costa Rica': [{'name': 'San Jose', 'timezone': 'America/Costa_Rica', 'longitude': -84.09}], 'Panama': [{'name': 'Panama City', 'timezone': 'America/Panama', 'longitude': -79.52}], 'Brazil': [{'name': 'Sao Paulo (BRT)', 'timezone': 'America/Sao_Paulo', 'longitude': -46.63}, {'name': 'Rio de Janeiro (BRT)', 'timezone': 'America/Sao_Paulo', 'longitude': -43.17}, {'name': 'Brasilia (BRT)', 'timezone': 'America/Sao_Paulo', 'longitude': -47.93}, {'name': 'Manaus (AMT, UTC-4)', 'timezone': 'America/Manaus', 'longitude': -60.02}, {'name': 'Fortaleza (BRT)', 'timezone': 'America/Fortaleza', 'longitude': -38.51}], 'Argentina': [{'name': 'Buenos Aires', 'timezone': 'America/Argentina/Buenos_Aires', 'longitude': -58.38}, {'name': 'Cordoba', 'timezone': 'America/Argentina/Cordoba', 'longitude': -64.18}, {'name': 'Mendoza', 'timezone': 'America/Argentina/Mendoza', 'longitude': -68.83}], 'Chile': [{'name': 'Santiago', 'timezone': 'America/Santiago', 'longitude': -70.65}, {'name': 'Valparaiso', 'timezone': 'America/Santiago', 'longitude': -71.63}], 'Colombia': [{'name': 'Bogota', 'timezone': 'America/Bogota', 'longitude': -74.08}, {'name': 'Medellin', 'timezone': 'America/Bogota', 'longitude': -75.56}, {'name': 'Cali', 'timezone': 'America/Bogota', 'longitude': -76.52}], 'Peru': [{'name': 'Lima', 'timezone': 'America/Lima', 'longitude': -77.04}, {'name': 'Cusco', 'timezone': 'America/Lima', 'longitude': -71.97}], 'Venezuela': [{'name': 'Caracas', 'timezone': 'America/Caracas', 'longitude': -66.92}], 'Ecuador': [{'name': 'Quito', 'timezone': 'America/Guayaquil', 'longitude': -78.52}, {'name': 'Guayaquil', 'timezone': 'America/Guayaquil', 'longitude': -79.9}], 'Australia': [{'name': 'Sydney (AEST)', 'timezone': 'Australia/Sydney', 'longitude': 151.21}, {'name': 'Melbourne (AEST)', 'timezone': 'Australia/Melbourne', 'longitude': 144.96}, {'name': 'Brisbane (AEST, no DST)', 'timezone': 'Australia/Brisbane', 'longitude': 153.02}, {'name': 'Adelaide (ACST, UTC+9:30)', 'timezone': 'Australia/Adelaide', 'longitude': 138.6}, {'name': 'Perth (AWST, UTC+8)', 'timezone': 'Australia/Perth', 'longitude': 115.86}, {'name': 'Darwin (ACST, no DST)', 'timezone': 'Australia/Darwin', 'longitude': 130.84}, {'name': 'Hobart (AEST)', 'timezone': 'Australia/Hobart', 'longitude': 147.33}, {'name': 'Canberra (AEST)', 'timezone': 'Australia/Sydney', 'longitude': 149.13}], 'New Zealand': [{'name': 'Auckland', 'timezone': 'Pacific/Auckland', 'longitude': 174.76}, {'name': 'Wellington', 'timezone': 'Pacific/Auckland', 'longitude': 174.78}, {'name': 'Christchurch', 'timezone': 'Pacific/Auckland', 'longitude': 172.64}], 'Guam': [{'name': 'Hagatna (Guam)', 'timezone': 'Pacific/Guam', 'longitude': 144.79}], 'Northern Mariana Islands': [{'name': 'Saipan', 'timezone': 'Pacific/Saipan', 'longitude': 145.75}], 'Fiji': [{'name': 'Suva', 'timezone': 'Pacific/Fiji', 'longitude': 178.44}], 'Papua New Guinea': [{'name': 'Port Moresby', 'timezone': 'Pacific/Port_Moresby', 'longitude': 147.19}]}

def get_countries() -> list:
    """국가 목록 반환 (알파벳순) — 드롭박스 1단계"""
    return sorted(COUNTRY_CITY_DB.keys())

def get_cities(country: str) -> list:
    """국가 선택 후 도시 목록 반환 — 드롭박스 2단계
    반환 형식: [{"name": "Seoul", "timezone": "Asia/Seoul", "longitude": 126.98}, ...]
    """
    return COUNTRY_CITY_DB.get(country, [])

def get_city_names(country: str) -> list:
    """도시 이름만 리스트로 반환 (UI 표시용)"""
    return [c["name"] for c in get_cities(country)]

def lookup_city_dropdown(country: str, city_name: str):
    """국가+도시명으로 (timezone, longitude) 반환
    city_name은 괄호 있어도 없어도 OK
    예) "Los Angeles (PT)" → ("America/Los_Angeles", -118.24)
    """
    cities = COUNTRY_CITY_DB.get(country, [])
    for c in cities:
        base = c["name"].split(" (")[0].strip()
        if c["name"] == city_name or base == city_name or base == city_name.split(" (")[0].strip():
            return c["timezone"], c["longitude"]
    return None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
사주 완전 계산 엔진 v2
- 생년월일 + 시간(선택) + 성별 + 국가/도시 입력
- 진태양시 보정 (경도 기반)
- 사주 4기둥 (시간 미입력 시 3기둥, 오류 없음)
- 오행 분포 / 일간 강약
- 용신·기신 (억부법)
- 대운 (10개, 성별·년간 기반)
- 세운 (현재~10년)
"""

import math
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo, available_timezones

# ══════════════════════════════════════════════════════════
# 1. 기본 데이터
# ══════════════════════════════════════════════════════════
CHEONGAN      = ["갑","을","병","정","무","기","경","신","임","계"]
CHEONGAN_HJ   = ["甲","乙","丙","丁","戊","己","庚","辛","壬","癸"]
JIJI          = ["자","축","인","묘","진","사","오","미","신","유","술","해"]
JIJI_HJ       = ["子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥"]
CG_OHAENG     = ["목","목","화","화","토","토","금","금","수","수"]
CG_EUMYANG    = ["양","음","양","음","양","음","양","음","양","음"]
JJ_OHAENG     = ["수","토","목","목","토","화","화","토","금","금","토","수"]
JJ_EUMYANG    = ["양","음","양","음","양","음","양","음","양","음","양","음"]

OHAENG_LIST   = ["목","화","토","금","수"]
OHAENG_HJ     = {"목":"木","화":"火","토":"土","금":"金","수":"水"}

# 지장간 (본기 중심)
JIJANGGAN = {
    "자":[("계",1.0)],
    "축":[("기",0.6),("계",0.2),("신",0.2)],
    "인":[("갑",0.6),("병",0.2),("무",0.2)],
    "묘":[("을",1.0)],
    "진":[("무",0.6),("을",0.2),("계",0.2)],
    "사":[("병",0.6),("무",0.2),("경",0.2)],
    "오":[("정",0.7),("기",0.3)],
    "미":[("기",0.6),("정",0.2),("을",0.2)],
    "신":[("경",0.6),("임",0.2),("무",0.2)],
    "유":[("신",1.0)],
    "술":[("무",0.6),("신",0.2),("정",0.2)],
    "해":[("임",0.7),("갑",0.3)],
}

SANGSAENG = {"목":"화","화":"토","토":"금","금":"수","수":"목"}
SANGGEUK  = {"목":"토","토":"수","수":"화","화":"금","금":"목"}

# 도시 → (타임존, 경도) 매핑 — 전 세계 주요 도시 (영문/한글 모두 지원)
CITY_DB = {
    # ── Korea ────────────────────────────────────────────
    "Seoul":("Asia/Seoul",126.98), "Busan":("Asia/Seoul",129.07),
    "Daegu":("Asia/Seoul",128.60), "Incheon":("Asia/Seoul",126.70),
    "Gwangju":("Asia/Seoul",126.85), "Daejeon":("Asia/Seoul",127.38),
    "Ulsan":("Asia/Seoul",129.31), "Jeju":("Asia/Seoul",126.53),
    "Suwon":("Asia/Seoul",127.02), "Changwon":("Asia/Seoul",128.68),
    # 한글도 동시 지원
    "서울":("Asia/Seoul",126.98), "부산":("Asia/Seoul",129.07),
    "대구":("Asia/Seoul",128.60), "인천":("Asia/Seoul",126.70),
    "광주":("Asia/Seoul",126.85), "대전":("Asia/Seoul",127.38),
    "울산":("Asia/Seoul",129.31), "제주":("Asia/Seoul",126.53),

    # ── Japan ─────────────────────────────────────────────
    "Tokyo":("Asia/Tokyo",139.69), "Osaka":("Asia/Tokyo",135.50),
    "Sapporo":("Asia/Tokyo",141.35), "Nagoya":("Asia/Tokyo",136.91),
    "Fukuoka":("Asia/Tokyo",130.40), "Kyoto":("Asia/Tokyo",135.77),
    "Yokohama":("Asia/Tokyo",139.64), "Kobe":("Asia/Tokyo",135.19),
    "Hiroshima":("Asia/Tokyo",132.46), "Sendai":("Asia/Tokyo",140.87),
    "Naha":("Asia/Tokyo",127.68),

    # ── China ─────────────────────────────────────────────
    "Beijing":("Asia/Shanghai",116.40), "Shanghai":("Asia/Shanghai",121.47),
    "Guangzhou":("Asia/Shanghai",113.26), "Shenzhen":("Asia/Shanghai",114.06),
    "Chengdu":("Asia/Shanghai",104.07), "Chongqing":("Asia/Shanghai",106.55),
    "Wuhan":("Asia/Shanghai",114.31), "Nanjing":("Asia/Shanghai",118.80),
    "Hangzhou":("Asia/Shanghai",120.15), "Xi'an":("Asia/Shanghai",108.93),
    "Harbin":("Asia/Shanghai",126.65), "Kunming":("Asia/Shanghai",102.83),
    "Urumqi":("Asia/Shanghai",87.62),

    # ── Hong Kong / Macau / Taiwan ────────────────────────
    "Hong Kong":("Asia/Hong_Kong",114.17),
    "Macau":("Asia/Macau",113.55),
    "Taipei":("Asia/Taipei",121.55),
    "Kaohsiung":("Asia/Taipei",120.30),

    # ── Russia ────────────────────────────────────────────
    "Moscow":("Europe/Moscow",37.62),
    "Saint Petersburg":("Europe/Moscow",30.32),
    "Vladivostok":("Asia/Vladivostok",131.88),
    "Khabarovsk":("Asia/Vladivostok",135.07),
    "Novosibirsk":("Asia/Novosibirsk",82.93),
    "Yekaterinburg":("Asia/Yekaterinburg",60.60),

    # ── Southeast Asia ────────────────────────────────────
    "Singapore":("Asia/Singapore",103.82),
    "Bangkok":("Asia/Bangkok",100.52),
    "Chiang Mai":("Asia/Bangkok",98.98),
    "Jakarta":("Asia/Jakarta",106.84),
    "Bali":("Asia/Makassar",115.22),
    "Surabaya":("Asia/Makassar",112.74),
    "Manado":("Asia/Jayapura",124.84),
    "Hanoi":("Asia/Ho_Chi_Minh",105.85),
    "Ho Chi Minh City":("Asia/Ho_Chi_Minh",106.66),
    "Da Nang":("Asia/Ho_Chi_Minh",108.22),
    "Manila":("Asia/Manila",120.98),
    "Cebu":("Asia/Manila",123.89),
    "Kuala Lumpur":("Asia/Kuala_Lumpur",101.69),
    "Kota Kinabalu":("Asia/Kuching",116.07),
    "Yangon":("Asia/Yangon",96.17),
    "Phnom Penh":("Asia/Phnom_Penh",104.92),
    "Vientiane":("Asia/Vientiane",102.63),
    "Dhaka":("Asia/Dhaka",90.41),

    # ── India ─────────────────────────────────────────────
    "Mumbai":("Asia/Kolkata",72.88),
    "New Delhi":("Asia/Kolkata",77.21),
    "Bangalore":("Asia/Kolkata",77.59),
    "Hyderabad":("Asia/Kolkata",78.47),
    "Chennai":("Asia/Kolkata",80.27),
    "Kolkata":("Asia/Kolkata",88.37),
    "Ahmedabad":("Asia/Kolkata",72.59),
    "Pune":("Asia/Kolkata",73.86),

    # ── Middle East ───────────────────────────────────────
    "Dubai":("Asia/Dubai",55.30),
    "Abu Dhabi":("Asia/Dubai",54.37),
    "Riyadh":("Asia/Riyadh",46.72),
    "Kuwait City":("Asia/Kuwait",47.98),
    "Doha":("Asia/Qatar",51.53),
    "Tehran":("Asia/Tehran",51.42),
    "Karachi":("Asia/Karachi",67.01),
    "Islamabad":("Asia/Karachi",73.05),
    "Istanbul":("Europe/Istanbul",28.98),
    "Colombo":("Asia/Colombo",79.86),
    "Kathmandu":("Asia/Kathmandu",85.32),
    "Tashkent":("Asia/Tashkent",69.24),
    "Almaty":("Asia/Almaty",76.95),

    # ── Central Asia / Caucasus ───────────────────────────
    # Kazakhstan (East UTC+6)
    "Almaty":("Asia/Almaty",76.95),
    "Astana":("Asia/Almaty",71.45),
    "Nur-Sultan":("Asia/Almaty",71.45),
    # Kazakhstan (West UTC+5)
    "Aktau":("Asia/Aqtau",51.18),
    "Aktobe":("Asia/Aqtobe",57.21),
    "Atyrau":("Asia/Atyrau",51.88),
    "Oral":("Asia/Oral",51.37),
    "Kyzylorda":("Asia/Qyzylorda",65.51),
    # Uzbekistan (UTC+5)
    "Samarkand":("Asia/Samarkand",66.97),
    "Bukhara":("Asia/Samarkand",64.42),
    "Namangan":("Asia/Tashkent",71.67),
    "Andijan":("Asia/Tashkent",72.34),
    "Shymkent":("Asia/Tashkent",69.60),
    # Kyrgyzstan (UTC+6)
    "Bishkek":("Asia/Bishkek",74.59),
    "Osh":("Asia/Bishkek",72.80),
    # Tajikistan (UTC+5)
    "Dushanbe":("Asia/Dushanbe",68.78),
    "Khujand":("Asia/Dushanbe",69.62),
    # Turkmenistan (UTC+5)
    "Ashgabat":("Asia/Ashgabat",58.38),
    "Turkmenabat":("Asia/Ashgabat",63.58),
    # Afghanistan (UTC+4:30)
    "Kabul":("Asia/Kabul",69.18),
    "Herat":("Asia/Kabul",62.20),
    "Kandahar":("Asia/Kabul",65.71),
    "Mazar-i-Sharif":("Asia/Kabul",67.11),
    # Azerbaijan (UTC+4)
    "Baku":("Asia/Baku",49.87),
    # Georgia (UTC+4)
    "Tbilisi":("Asia/Tbilisi",44.83),
    "Batumi":("Asia/Tbilisi",41.63),
    # Armenia (UTC+4)
    "Yerevan":("Asia/Yerevan",44.51),
    # Mongolia (East UTC+8)
    "Ulaanbaatar":("Asia/Ulaanbaatar",106.92),
    "Darkhan":("Asia/Ulaanbaatar",105.92),
    "Erdenet":("Asia/Ulaanbaatar",104.08),
    # Mongolia (West UTC+7)
    "Khovd":("Asia/Hovd",91.64),

    # ── Africa ────────────────────────────────────────────
    "Cairo":("Africa/Cairo",31.25),
    "Johannesburg":("Africa/Johannesburg",28.04),
    "Nairobi":("Africa/Nairobi",36.82),
    "Lagos":("Africa/Lagos",3.39),
    "Casablanca":("Africa/Casablanca",-7.59),
    "Addis Ababa":("Africa/Addis_Ababa",38.74),
    "Accra":("Africa/Accra",0.00),

    # ── Europe ────────────────────────────────────────────
    "London":("Europe/London",-0.13),
    "Dublin":("Europe/Dublin",-6.26),
    "Lisbon":("Europe/Lisbon",-9.14),
    "Madrid":("Europe/Madrid",-3.70),
    "Barcelona":("Europe/Madrid",2.17),
    "Paris":("Europe/Paris",2.35),
    "Brussels":("Europe/Brussels",4.35),
    "Amsterdam":("Europe/Amsterdam",4.90),
    "Berlin":("Europe/Berlin",13.41),
    "Hamburg":("Europe/Berlin",10.00),
    "Munich":("Europe/Berlin",11.58),
    "Frankfurt":("Europe/Berlin",8.68),
    "Zurich":("Europe/Zurich",8.55),
    "Vienna":("Europe/Vienna",16.37),
    "Prague":("Europe/Prague",14.42),
    "Warsaw":("Europe/Warsaw",21.01),
    "Budapest":("Europe/Budapest",19.04),
    "Rome":("Europe/Rome",12.50),
    "Milan":("Europe/Rome",9.19),
    "Stockholm":("Europe/Stockholm",18.07),
    "Copenhagen":("Europe/Copenhagen",12.57),
    "Oslo":("Europe/Oslo",10.75),
    "Helsinki":("Europe/Helsinki",24.94),
    "Athens":("Europe/Athens",23.73),
    "Bucharest":("Europe/Bucharest",26.10),
    "Sofia":("Europe/Sofia",23.32),
    "Kyiv":("Europe/Kyiv",30.52),

    # ── USA ───────────────────────────────────────────────
    "New York":("America/New_York",-74.01),
    "Washington DC":("America/New_York",-77.04),
    "Boston":("America/New_York",-71.06),
    "Miami":("America/New_York",-80.19),
    "Atlanta":("America/New_York",-84.39),
    "Philadelphia":("America/New_York",-75.16),
    "Chicago":("America/Chicago",-87.63),
    "Dallas":("America/Chicago",-96.80),
    "Houston":("America/Chicago",-95.37),
    "Minneapolis":("America/Chicago",-93.27),
    "New Orleans":("America/Chicago",-90.07),
    "Denver":("America/Denver",-104.99),
    "Salt Lake City":("America/Denver",-111.89),
    "Phoenix":("America/Phoenix",-112.07),
    "Los Angeles":("America/Los_Angeles",-118.24),
    "San Francisco":("America/Los_Angeles",-122.42),
    "Seattle":("America/Los_Angeles",-122.33),
    "Las Vegas":("America/Los_Angeles",-115.14),
    "Portland":("America/Los_Angeles",-122.68),
    "San Diego":("America/Los_Angeles",-117.16),
    "Anchorage":("America/Anchorage",-149.90),
    "Honolulu":("Pacific/Honolulu",-157.83),
    "San Juan":("America/Puerto_Rico",-66.11),

    # ── Canada ────────────────────────────────────────────
    "Toronto":("America/Toronto",-79.38),
    "Ottawa":("America/Toronto",-75.69),
    "Montreal":("America/Toronto",-73.57),
    "Vancouver":("America/Vancouver",-123.12),
    "Calgary":("America/Edmonton",-114.07),
    "Edmonton":("America/Edmonton",-113.49),
    "Winnipeg":("America/Winnipeg",-97.14),
    "Halifax":("America/Halifax",-63.57),
    "St. John's":("America/St_Johns",-52.71),

    # ── Mexico / Central America ──────────────────────────
    "Mexico City":("America/Mexico_City",-99.13),
    "Guadalajara":("America/Mexico_City",-103.35),
    "Monterrey":("America/Monterrey",-100.32),
    "Tijuana":("America/Tijuana",-117.03),
    "Cancun":("America/Cancun",-86.85),
    "Panama City":("America/Panama",-79.52),
    "San Jose":("America/Costa_Rica",-84.09),

    # ── South America ─────────────────────────────────────
    "Sao Paulo":("America/Sao_Paulo",-46.63),
    "Rio de Janeiro":("America/Sao_Paulo",-43.17),
    "Brasilia":("America/Sao_Paulo",-47.93),
    "Manaus":("America/Manaus",-60.02),
    "Buenos Aires":("America/Argentina/Buenos_Aires",-58.38),
    "Santiago":("America/Santiago",-70.65),
    "Bogota":("America/Bogota",-74.08),
    "Lima":("America/Lima",-77.04),
    "Caracas":("America/Caracas",-66.92),
    "Quito":("America/Guayaquil",-78.52),

    # ── Oceania / Pacific ─────────────────────────────────
    "Sydney":("Australia/Sydney",151.21),
    "Melbourne":("Australia/Melbourne",144.96),
    "Brisbane":("Australia/Brisbane",153.02),
    "Adelaide":("Australia/Adelaide",138.60),
    "Perth":("Australia/Perth",115.86),
    "Darwin":("Australia/Darwin",130.84),
    "Hobart":("Australia/Hobart",147.33),
    "Auckland":("Pacific/Auckland",174.76),
    "Wellington":("Pacific/Auckland",174.78),
    "Christchurch":("Pacific/Auckland",172.64),
    "Guam":("Pacific/Guam",144.79),
    "Saipan":("Pacific/Saipan",145.75),
    "Fiji":("Pacific/Fiji",178.44),
    "Port Moresby":("Pacific/Port_Moresby",147.19),
}

# 영문 도시명도 지원
CITY_DB_EN = {
    # 한국
    "seoul":("Asia/Seoul",126.98), "busan":("Asia/Seoul",129.07),
    "jeju":("Asia/Seoul",126.53), "incheon":("Asia/Seoul",126.70),
    # 일본
    "tokyo":("Asia/Tokyo",139.69), "osaka":("Asia/Tokyo",135.50),
    "sapporo":("Asia/Tokyo",141.35), "nagoya":("Asia/Tokyo",136.91),
    "fukuoka":("Asia/Tokyo",130.40), "kyoto":("Asia/Tokyo",135.77),
    "naha":("Asia/Tokyo",127.68),
    # 중국
    "beijing":("Asia/Shanghai",116.40), "shanghai":("Asia/Shanghai",121.47),
    "guangzhou":("Asia/Shanghai",113.26), "shenzhen":("Asia/Shanghai",114.06),
    "chengdu":("Asia/Shanghai",104.07), "chongqing":("Asia/Shanghai",106.55),
    "wuhan":("Asia/Shanghai",114.31), "nanjing":("Asia/Shanghai",118.80),
    "hangzhou":("Asia/Shanghai",120.15), "xian":("Asia/Shanghai",108.93),
    "harbin":("Asia/Shanghai",126.65), "urumqi":("Asia/Shanghai",87.62),
    # 홍콩/대만
    "hong kong":("Asia/Hong_Kong",114.17),
    "taipei":("Asia/Taipei",121.55),
    "kaohsiung":("Asia/Taipei",120.30),
    "macau":("Asia/Macau",113.55),
    # 러시아
    "moscow":("Europe/Moscow",37.62),
    "saint petersburg":("Europe/Moscow",30.32),
    "vladivostok":("Asia/Vladivostok",131.88),
    "khabarovsk":("Asia/Vladivostok",135.07),
    "novosibirsk":("Asia/Novosibirsk",82.93),
    "yekaterinburg":("Asia/Yekaterinburg",60.60),
    # 동남아
    "singapore":("Asia/Singapore",103.82),
    "bangkok":("Asia/Bangkok",100.52),
    "chiang mai":("Asia/Bangkok",98.98),
    "jakarta":("Asia/Jakarta",106.84),
    "bali":("Asia/Makassar",115.22),
    "surabaya":("Asia/Makassar",112.74),
    "hanoi":("Asia/Ho_Chi_Minh",105.85),
    "ho chi minh":("Asia/Ho_Chi_Minh",106.66),
    "saigon":("Asia/Ho_Chi_Minh",106.66),
    "da nang":("Asia/Ho_Chi_Minh",108.22),
    "manila":("Asia/Manila",120.98),
    "cebu":("Asia/Manila",123.89),
    "kuala lumpur":("Asia/Kuala_Lumpur",101.69),
    "kl":("Asia/Kuala_Lumpur",101.69),
    "yangon":("Asia/Yangon",96.17),
    "rangoon":("Asia/Yangon",96.17),
    "phnom penh":("Asia/Phnom_Penh",104.92),
    "dhaka":("Asia/Dhaka",90.41),
    # 인도
    "mumbai":("Asia/Kolkata",72.88),
    "bombay":("Asia/Kolkata",72.88),
    "new delhi":("Asia/Kolkata",77.21),
    "delhi":("Asia/Kolkata",77.21),
    "bangalore":("Asia/Kolkata",77.59),
    "bengaluru":("Asia/Kolkata",77.59),
    "hyderabad":("Asia/Kolkata",78.47),
    "chennai":("Asia/Kolkata",80.27),
    "madras":("Asia/Kolkata",80.27),
    "kolkata":("Asia/Kolkata",88.37),
    "calcutta":("Asia/Kolkata",88.37),
    "pune":("Asia/Kolkata",73.86),
    # 중동
    "dubai":("Asia/Dubai",55.30),
    "abu dhabi":("Asia/Dubai",54.37),
    "riyadh":("Asia/Riyadh",46.72),
    "kuwait":("Asia/Kuwait",47.98),
    "doha":("Asia/Qatar",51.53),
    "tehran":("Asia/Tehran",51.42),
    "karachi":("Asia/Karachi",67.01),
    "islamabad":("Asia/Karachi",73.05),
    "istanbul":("Europe/Istanbul",28.98),
    "colombo":("Asia/Colombo",79.86),
    "kathmandu":("Asia/Kathmandu",85.32),
    "tashkent":("Asia/Tashkent",69.24),
    "almaty":("Asia/Almaty",76.95),
    # 아프리카
    "cairo":("Africa/Cairo",31.25),
    "johannesburg":("Africa/Johannesburg",28.04),
    "nairobi":("Africa/Nairobi",36.82),
    "lagos":("Africa/Lagos",3.39),
    "casablanca":("Africa/Casablanca",-7.59),
    "addis ababa":("Africa/Addis_Ababa",38.74),
    # 유럽
    "london":("Europe/London",-0.13),
    "dublin":("Europe/Dublin",-6.26),
    "lisbon":("Europe/Lisbon",-9.14),
    "madrid":("Europe/Madrid",-3.70),
    "barcelona":("Europe/Madrid",2.17),
    "paris":("Europe/Paris",2.35),
    "brussels":("Europe/Brussels",4.35),
    "amsterdam":("Europe/Amsterdam",4.90),
    "berlin":("Europe/Berlin",13.41),
    "hamburg":("Europe/Berlin",10.00),
    "munich":("Europe/Berlin",11.58),
    "frankfurt":("Europe/Berlin",8.68),
    "zurich":("Europe/Zurich",8.55),
    "vienna":("Europe/Vienna",16.37),
    "prague":("Europe/Prague",14.42),
    "warsaw":("Europe/Warsaw",21.01),
    "budapest":("Europe/Budapest",19.04),
    "rome":("Europe/Rome",12.50),
    "milan":("Europe/Rome",9.19),
    "stockholm":("Europe/Stockholm",18.07),
    "copenhagen":("Europe/Copenhagen",12.57),
    "oslo":("Europe/Oslo",10.75),
    "helsinki":("Europe/Helsinki",24.94),
    "athens":("Europe/Athens",23.73),
    "bucharest":("Europe/Bucharest",26.10),
    "sofia":("Europe/Sofia",23.32),
    "kyiv":("Europe/Kyiv",30.52),
    "kiev":("Europe/Kyiv",30.52),
    # 미국
    "new york":("America/New_York",-74.01),
    "nyc":("America/New_York",-74.01),
    "washington":("America/New_York",-77.04),
    "boston":("America/New_York",-71.06),
    "miami":("America/New_York",-80.19),
    "atlanta":("America/New_York",-84.39),
    "philadelphia":("America/New_York",-75.16),
    "chicago":("America/Chicago",-87.63),
    "dallas":("America/Chicago",-96.80),
    "houston":("America/Chicago",-95.37),
    "minneapolis":("America/Chicago",-93.27),
    "new orleans":("America/Chicago",-90.07),
    "denver":("America/Denver",-104.99),
    "salt lake city":("America/Denver",-111.89),
    "phoenix":("America/Phoenix",-112.07),
    "los angeles":("America/Los_Angeles",-118.24),
    "la":("America/Los_Angeles",-118.24),
    "san francisco":("America/Los_Angeles",-122.42),
    "sf":("America/Los_Angeles",-122.42),
    "seattle":("America/Los_Angeles",-122.33),
    "las vegas":("America/Los_Angeles",-115.14),
    "portland":("America/Los_Angeles",-122.68),
    "san diego":("America/Los_Angeles",-117.16),
    "anchorage":("America/Anchorage",-149.90),
    "honolulu":("Pacific/Honolulu",-157.83),
    "san juan":("America/Puerto_Rico",-66.11),
    # 캐나다
    "toronto":("America/Toronto",-79.38),
    "ottawa":("America/Toronto",-75.69),
    "montreal":("America/Toronto",-73.57),
    "vancouver":("America/Vancouver",-123.12),
    "calgary":("America/Edmonton",-114.07),
    "edmonton":("America/Edmonton",-113.49),
    "winnipeg":("America/Winnipeg",-97.14),
    "halifax":("America/Halifax",-63.57),
    "st. john's":("America/St_Johns",-52.71),
    # 멕시코/중미
    "mexico city":("America/Mexico_City",-99.13),
    "guadalajara":("America/Mexico_City",-103.35),
    "monterrey":("America/Monterrey",-100.32),
    "tijuana":("America/Tijuana",-117.03),
    "cancun":("America/Cancun",-86.85),
    "panama city":("America/Panama",-79.52),
    "san jose":("America/Costa_Rica",-84.09),
    # 남미
    "sao paulo":("America/Sao_Paulo",-46.63),
    "rio de janeiro":("America/Sao_Paulo",-43.17),
    "rio":("America/Sao_Paulo",-43.17),
    "brasilia":("America/Sao_Paulo",-47.93),
    "manaus":("America/Manaus",-60.02),
    "buenos aires":("America/Argentina/Buenos_Aires",-58.38),
    "santiago":("America/Santiago",-70.65),
    "bogota":("America/Bogota",-74.08),
    "lima":("America/Lima",-77.04),
    "caracas":("America/Caracas",-66.92),
    "quito":("America/Guayaquil",-78.52),
    # 중앙아시아/코카서스
    "almaty":("Asia/Almaty",76.95),
    "astana":("Asia/Almaty",71.45),
    "nur-sultan":("Asia/Almaty",71.45),
    "aktau":("Asia/Aqtau",51.18),
    "aktobe":("Asia/Aqtobe",57.21),
    "atyrau":("Asia/Atyrau",51.88),
    "oral":("Asia/Oral",51.37),
    "kyzylorda":("Asia/Qyzylorda",65.51),
    "tashkent":("Asia/Tashkent",69.24),
    "samarkand":("Asia/Samarkand",66.97),
    "bukhara":("Asia/Samarkand",64.42),
    "namangan":("Asia/Tashkent",71.67),
    "bishkek":("Asia/Bishkek",74.59),
    "osh":("Asia/Bishkek",72.80),
    "dushanbe":("Asia/Dushanbe",68.78),
    "ashgabat":("Asia/Ashgabat",58.38),
    "kabul":("Asia/Kabul",69.18),
    "herat":("Asia/Kabul",62.20),
    "baku":("Asia/Baku",49.87),
    "tbilisi":("Asia/Tbilisi",44.83),
    "yerevan":("Asia/Yerevan",44.51),
    "ulaanbaatar":("Asia/Ulaanbaatar",106.92),
    "ulan bator":("Asia/Ulaanbaatar",106.92),
    "khovd":("Asia/Hovd",91.64),
    "hovd":("Asia/Hovd",91.64),
    # 오세아니아
    "sydney":("Australia/Sydney",151.21),
    "melbourne":("Australia/Melbourne",144.96),
    "brisbane":("Australia/Brisbane",153.02),
    "adelaide":("Australia/Adelaide",138.60),
    "perth":("Australia/Perth",115.86),
    "darwin":("Australia/Darwin",130.84),
    "hobart":("Australia/Hobart",147.33),
    "auckland":("Pacific/Auckland",174.76),
    "wellington":("Pacific/Auckland",174.78),
    "christchurch":("Pacific/Auckland",172.64),
    "guam":("Pacific/Guam",144.79),
    "saipan":("Pacific/Saipan",145.75),
    "fiji":("Pacific/Fiji",178.44),
    "suva":("Pacific/Fiji",178.44),
    "port moresby":("Pacific/Port_Moresby",147.19),
}

def lookup_city(city_name: str):
    """도시명으로 타임존·경도 반환 (영문/한글/대소문자 무관). 없으면 None."""
    k = city_name.strip()
    # 1. 정확히 일치
    if k in CITY_DB:
        return CITY_DB[k]
    # 2. 대소문자 무시
    kl = k.lower()
    for key, val in CITY_DB.items():
        if key.lower() == kl:
            return val
    # 3. 영문 별칭 DB
    if kl in CITY_DB_EN:
        return CITY_DB_EN[kl]
    return None

# ══════════════════════════════════════════════════════════
# 2. 천문 계산 (율리우스일 / 태양황경)
# ══════════════════════════════════════════════════════════
def julian_day(y, m, d, h=12.0):
    if m <= 2:
        y -= 1; m += 12
    A = y // 100
    B = 2 - A + A // 4
    return (math.floor(365.25*(y+4716))
            + math.floor(30.6001*(m+1))
            + d + B - 1524.5 + h/24.0)

def solar_longitude(jd):
    """태양 황경 (도)"""
    n   = jd - 2451545.0
    L   = (280.460 + 0.9856474*n) % 360
    g   = math.radians((357.528 + 0.9856003*n) % 360)
    lam = (L + 1.915*math.sin(g) + 0.020*math.sin(2*g)) % 360
    return lam

# ══════════════════════════════════════════════════════════
# 3. 기둥 계산
# ══════════════════════════════════════════════════════════
_JD_ANCHOR = julian_day(1949, 10, 1, 0)   # 갑자일 기준

def year_pillar(saju_year):
    idx = (saju_year - 1984) % 60
    return idx % 10, idx % 12

def saju_year_from_dt(y, m, d, h_frac):
    lam = solar_longitude(julian_day(y, m, d, h_frac))
    if m <= 2 and 270 <= lam < 315:
        return y - 1
    return y

def month_branch_from_jd(jd):
    lam = solar_longitude(jd)
    return int(((lam - 315) % 360) // 30)   # 0=인월

def month_pillar(y_stem, jd):
    mb     = month_branch_from_jd(jd)
    branch = (mb + 2) % 12
    first  = {0:2,5:2, 1:4,6:4, 2:6,7:6, 3:8,8:8, 4:0,9:0}
    stem   = (first[y_stem] + mb) % 10
    return stem, branch

def day_pillar(y, m, d):
    jd   = julian_day(y, m, d, 0)
    diff = round(jd - _JD_ANCHOR)
    idx  = diff % 60
    return idx % 10, idx % 12

def hour_pillar(d_stem, h, mi):
    t      = h + mi/60.0
    branch = int(((t + 1) % 24) // 2)
    first  = {0:0,5:0, 1:2,6:2, 2:4,7:4, 3:6,8:6, 4:8,9:8}
    stem   = (first[d_stem] + branch) % 10
    return stem, branch

# ══════════════════════════════════════════════════════════
# 4. 오행 분석
# ══════════════════════════════════════════════════════════
def count_ohaeng(pillars):
    counts = {o: 0.0 for o in OHAENG_LIST}
    for p in pillars:
        if p is None:
            continue
        s, b = p
        counts[CG_OHAENG[s]] += 1.0
        for gan, w in JIJANGGAN[JIJI[b]]:
            counts[CG_OHAENG[CHEONGAN.index(gan)]] += w
    return counts

def ilgan_strength(d_stem, pillars, counts):
    me     = CG_OHAENG[d_stem]
    helper = next(k for k,v in SANGSAENG.items() if v == me)
    support= counts[me] + counts[helper]
    total  = sum(counts.values())
    drain  = total - support
    # 월령 득령
    mp = pillars[1]
    if mp and JJ_OHAENG[mp[1]] in (me, helper):
        support += 1.0
    return support >= drain, round(support,2), round(drain,2)

def yongsin_gisin(d_stem, is_strong, counts):
    """
    용신·기신·희신·구신·한신 산출 (억부법)

    신강(身强) → 설기(洩氣)·재(財)·관(官)으로 억제
    신약(身弱) → 인성(印星)·비겁(比劫)으로 부조

    오신(五神):
      용신(用神) — 핵심 필요 오행
      희신(喜神) — 용신을 생해주는 오행 (간접 도움)
      기신(忌神) — 가장 해로운 오행
      구신(仇神) — 기신을 생해주는 오행 (간접 해악)
      한신(閑神) — 중립 오행
    """
    me      = CG_OHAENG[d_stem]
    helper  = next(k for k,v in SANGSAENG.items() if v == me)   # 인성
    child   = SANGSAENG[me]                                      # 식상
    wealth  = SANGGEUK[me]                                       # 재성
    officer = next(k for k,v in SANGGEUK.items() if v == me)    # 관성

    if is_strong:
        # 신강 → 억제 필요: 식상·재성·관성이 용신 후보
        ys_cands = [child, wealth, officer]
        gs_cands = [me, helper]
    else:
        # 신약 → 부조 필요: 인성·비겁이 용신 후보
        ys_cands = [helper, me]
        gs_cands = [officer, wealth, child]

    # 용신: 후보 중 사주에 가장 부족한 것
    yongsin = min(ys_cands, key=lambda o: counts[o])
    # 기신: 후보 중 가장 과한 것
    gisin   = max(gs_cands, key=lambda o: counts[o])

    # 희신: 용신을 생해주는 오행
    # (용신이 A라면, A를 생하는 오행 = B→A 에서 B)
    heesin = next(k for k, v in SANGSAENG.items() if v == yongsin)

    # 구신: 기신을 생해주는 오행
    # (기신이 C라면, C를 생하는 오행 = D→C 에서 D)
    gusin  = next(k for k, v in SANGSAENG.items() if v == gisin)

    # 한신: 나머지 1개 (용신·희신·기신·구신 제외)
    all_oh = set(OHAENG_LIST)
    hansin_set = all_oh - {yongsin, heesin, gisin, gusin}
    hansin = list(hansin_set)[0] if hansin_set else None

    return {
        "yongsin": yongsin,   # 용신
        "heesin":  heesin,    # 희신
        "gisin":   gisin,     # 기신
        "gusin":   gusin,     # 구신
        "hansin":  hansin,    # 한신
    }

# ══════════════════════════════════════════════════════════
# 5. 대운 계산
# ══════════════════════════════════════════════════════════
def find_next_jieqi(jd, forward=True):
    """다음(또는 이전) 절기 율리우스일 반환"""
    step = 1.0 if forward else -1.0
    cur  = solar_longitude(jd)
    j    = jd + step
    for _ in range(365):
        nxt = solar_longitude(j)
        diff = (nxt - cur) % 360
        if forward and diff > 0.5:
            return j
        if not forward and diff < 359.5:
            return j
        cur = nxt
        j  += step
    return j

def daewoon_list(birth_year, birth_month, birth_day, birth_h_frac,
                 y_stem, m_stem, m_branch, gender, count=10):
    """
    대운 목록 반환
    - gender: 'M' 남자 / 'F' 여자
    - 양남음녀 순행, 음남양녀 순행
    """
    y_eumyang = CG_EUMYANG[y_stem]   # 년간 음양
    # 순행 여부: (양년+남) or (음년+여) → 순행
    if (y_eumyang == "양" and gender == "M") or (y_eumyang == "음" and gender == "F"):
        forward = True
    else:
        forward = False

    birth_jd = julian_day(birth_year, birth_month, birth_day, birth_h_frac)

    # 출생 → 첫 절기까지 날 수 → 3일 = 1년
    next_jieqi_jd = find_next_jieqi(birth_jd, forward=forward)
    days_to_jieqi = abs(next_jieqi_jd - birth_jd)
    years_to_start = days_to_jieqi / 3.0   # 대운 시작 나이

    result = []
    for i in range(count):
        age  = years_to_start + i * 10
        year = birth_year + int(age)
        if forward:
            idx  = (m_stem + 1 + i) % 10
            bidx = (m_branch + 1 + i) % 12
        else:
            idx  = (m_stem - 1 - i) % 10
            bidx = (m_branch - 1 - i) % 12
        result.append({
            "index":  i + 1,
            "age":    round(age, 1),
            "year":   year,
            "ganji":  CHEONGAN[idx] + JIJI[bidx],
            "hanja":  CHEONGAN_HJ[idx] + JIJI_HJ[bidx],
            "stem_ohaeng":   CG_OHAENG[idx],
            "branch_ohaeng": JJ_OHAENG[bidx],
            "forward": forward,
        })
    return result, round(years_to_start, 1)

# ══════════════════════════════════════════════════════════
# 6. 세운 계산
# ══════════════════════════════════════════════════════════
def sewoon_list(birth_year, current_year=None, count=10):
    """현재~count년 세운 목록"""
    if current_year is None:
        current_year = datetime.now().year
    result = []
    for i in range(count):
        y    = current_year + i
        age  = y - birth_year
        idx  = (y - 1984) % 60
        s, b = idx % 10, idx % 12
        result.append({
            "year":  y,
            "age":   age,
            "ganji": CHEONGAN[s] + JIJI[b],
            "hanja": CHEONGAN_HJ[s] + JIJI_HJ[b],
            "stem_ohaeng":   CG_OHAENG[s],
            "branch_ohaeng": JJ_OHAENG[b],
        })
    return result

# ══════════════════════════════════════════════════════════
# 7. 메인 계산 함수
# ══════════════════════════════════════════════════════════
def calculate_saju(year, month, day,
                   hour=None, minute=0,
                   gender="M",
                   country=None,
                   city=None,
                   timezone_name=None,
                   longitude=None,
                   sewoon_years=10,
                   daewoon_count=10):
    """
    사주 완전 계산

    Args:
        year/month/day  : 양력 생년월일
        hour/minute     : 출생 시각 (모르면 hour=None → 시주 없이 계산, 오류 없음)
        gender          : "M" 남자 / "F" 여자  (대운 순역 결정)
        country         : 출생 국가 (드롭박스 1단계, 예: "United States")
        city            : 출생 도시명 (드롭박스 2단계, 예: "Los Angeles (PT)")
        timezone_name   : 직접 타임존 지정 (예: "America/New_York")
        longitude       : 직접 경도 지정 (city 없을 때)
        sewoon_years    : 세운 몇 년치 출력
        daewoon_count   : 대운 몇 개 출력

    Returns:
        dict — 사주 전체 결과
    """
    # ── 타임존 · 경도 결정 ──────────────────────────────
    tz_str  = None
    lon     = longitude or 127.5   # 기본값: 서울

    # 1순위: 드롭박스 (country + city)
    if country and city:
        info = lookup_city_dropdown(country, city)
        if info:
            tz_str, lon = info
    # 2순위: 도시명 직접 입력
    if not tz_str and city:
        info = lookup_city(city)
        if info:
            tz_str, lon = info
        else:
            tz_str = timezone_name
    # 3순위: 타임존 직접 지정
    if not tz_str and timezone_name:
        tz_str = timezone_name

    # ── UTC 변환 ────────────────────────────────────────
    time_known = hour is not None
    if time_known and tz_str:
        try:
            tz  = ZoneInfo(tz_str)
            dt_local = datetime(year, month, day, hour, minute, tzinfo=tz)
            dt_utc   = dt_local.astimezone(ZoneInfo("UTC"))
            # 진태양시 보정: UTC + (경도 기준 태양시)
            solar_offset_min = (lon - 0) * 4 - dt_utc.utcoffset().total_seconds() / 60
            dt_solar = dt_utc + timedelta(minutes=solar_offset_min % (24*60) - 24*60
                                          if solar_offset_min > 720 else solar_offset_min % (24*60))
            sy, sm, sd = dt_solar.year, dt_solar.month, dt_solar.day
            sh, smi    = dt_solar.hour, dt_solar.minute
            solar_corrected = dt_solar.strftime("%Y-%m-%d %H:%M (태양시)")
        except Exception:
            sy, sm, sd, sh, smi = year, month, day, hour, minute
            solar_corrected = None
    elif time_known:
        # 타임존 모름 → 경도로만 보정 (KST=135도 기준 기본)
        std_lon = 135.0 if lon > 100 else (0 if -30 < lon < 30 else lon)
        offset_min = (lon - std_lon) * 4
        dt = datetime(year, month, day, hour, minute) + timedelta(minutes=offset_min)
        sy, sm, sd, sh, smi = dt.year, dt.month, dt.day, dt.hour, dt.minute
        solar_corrected = dt.strftime("%Y-%m-%d %H:%M (태양시 추정)")
    else:
        sy, sm, sd = year, month, day
        sh, smi    = 12, 0
        solar_corrected = None

    h_frac = sh + smi / 60.0 if time_known else 12.0

    # ── 야자시: 23시 이후 → 다음날 일주 ───────────────
    day_dt = datetime(sy, sm, sd)
    if time_known and sh == 23:
        day_dt += timedelta(days=1)

    # ── 사주 기둥 ──────────────────────────────────────
    saju_yr  = saju_year_from_dt(sy, sm, sd, h_frac)
    ys, yb   = year_pillar(saju_yr)
    jd       = julian_day(sy, sm, sd, h_frac)
    ms, mb   = month_pillar(ys, jd)
    ds, db   = day_pillar(day_dt.year, day_dt.month, day_dt.day)
    if time_known:
        hs, hb = hour_pillar(ds, sh, smi)
        hour_p = (hs, hb)
    else:
        hour_p = None

    pillars = [(ys,yb), (ms,mb), (ds,db), hour_p]

    # ── 오행 분석 ──────────────────────────────────────
    counts          = count_ohaeng(pillars)
    is_strong, sup, drn = ilgan_strength(ds, pillars, counts)
    osin = yongsin_gisin(ds, is_strong, counts)
    ys_name = osin["yongsin"]
    gs_name = osin["gisin"]

    # ── 대운 ──────────────────────────────────────────
    dw_list, dw_start = daewoon_list(
        year, month, day, h_frac,
        ys, ms, mb, gender, count=daewoon_count)

    # ── 세운 ──────────────────────────────────────────
    sw_list = sewoon_list(year, count=sewoon_years)

    # ── 포맷 헬퍼 ─────────────────────────────────────
    def fmt(p, label):
        if p is None:
            return {"label": label, "ganji": None, "note": "시간 미입력"}
        s, b = p
        return {
            "label":          label,
            "ganji":          CHEONGAN[s] + JIJI[b],
            "hanja":          CHEONGAN_HJ[s] + JIJI_HJ[b],
            "cheongan":       CHEONGAN[s],
            "jiji":           JIJI[b],
            "cheongan_ohaeng": CG_OHAENG[s],
            "cheongan_eumyang": CG_EUMYANG[s],
            "jiji_ohaeng":    JJ_OHAENG[b],
            "jiji_eumyang":   JJ_EUMYANG[b],
            "stem_index":     s,    # 0갑~9계 → 타로 숫자 매핑
            "branch_index":   b,    # 0자~11해 → 정/역방향
            "is_yang_branch": JJ_EUMYANG[b] == "양",  # 타로 정방향 여부
        }

    return {
        "meta": {
            "birth_date":      f"{year}-{month:02d}-{day:02d}",
            "birth_time":      f"{hour:02d}:{minute:02d}" if time_known else None,
            "time_known":      time_known,
            "gender":          "남자" if gender == "M" else "여자",
            "country":         country or "미입력",
            "city":            city or "미입력",
            "timezone":        tz_str or "미확인",
            "longitude":       lon,
            "solar_corrected": solar_corrected,
        },
        "pillars": {
            "year":  fmt(pillars[0], "년주"),
            "month": fmt(pillars[1], "월주"),
            "day":   fmt(pillars[2], "일주"),
            "hour":  fmt(pillars[3], "시주"),
        },
        "ilgan": {
            "cheongan": CHEONGAN[ds],
            "hanja":    CHEONGAN_HJ[ds],
            "ohaeng":   CG_OHAENG[ds],
            "eumyang":  CG_EUMYANG[ds],
            "stem_index": ds,
        },
        "ohaeng": {o: round(counts[o], 2) for o in OHAENG_LIST},
        "strength": {
            "label":     "신강(身强)" if is_strong else "신약(身弱)",
            "is_strong": is_strong,
            "support":   sup,
            "drain":     drn,
        },
        "yongsin": ys_name,          # 용신
        "heesin":  osin["heesin"],   # 희신
        "gisin":   gs_name,          # 기신
        "gusin":   osin["gusin"],    # 구신
        "hansin":  osin["hansin"],   # 한신
        "daewoon": {
            "start_age": dw_start,
            "direction": "순행" if dw_list and dw_list[0]["forward"] else "역행",
            "list": dw_list,
        },
        "sewoon": sw_list,
        "note": ("⚠ 시주 미포함 — 시간 입력 시 더 정확한 분석 가능"
                 if not time_known else None),
    }

# ══════════════════════════════════════════════════════════
# 8. 출력 함수
# ══════════════════════════════════════════════════════════
def print_result(r):
    m   = r["meta"]
    p   = r["pillars"]
    dw  = r["daewoon"]
    sw  = r["sewoon"]

    print()
    print("╔" + "═"*50 + "╗")
    print(f"║  사주 분석 결과{' ':34}║")
    print("╠" + "═"*50 + "╣")
    print(f"║  생년월일: {m['birth_date']}"
          + (f" {m['birth_time']}" if m['birth_time'] else " (시간 미입력)")
          + f"  {m['gender']}{' '*(18 - len(m['gender']))}║")
    print(f"║  출생지:   {m['city']:20} 경도 {m['longitude']:.1f}°{' ':5}║")
    if m["solar_corrected"]:
        print(f"║  진태양시: {m['solar_corrected']:38}║")
    print("╠" + "═"*50 + "╣")

    # 4기둥 표
    labels = ["시주", "일주", "월주", "년주"]
    cols   = [p["hour"], p["day"], p["month"], p["year"]]

    def cell(c, w=8):
        if c.get("ganji") is None:
            return f"{'──':^{w}}"
        return f"{c['ganji']:^{w}}"
    def hcell(c, w=8):
        if c.get("ganji") is None:
            return f"{'(모름)':^{w}}"
        return f"{c['hanja']:^{w}}"
    def ocell(c, w=8):
        if c.get("ganji") is None:
            return f"{'':^{w}}"
        return f"{c['cheongan_ohaeng']}{c['cheongan_eumyang'][0]}/{c['jiji_ohaeng']}{c['jiji_eumyang'][0]}"

    print("║  " + "  ".join(f"{l:^8}" for l in labels) + "       ║")
    print("║  " + "  ".join(cell(c) for c in cols)     + "       ║")
    print("║  " + "  ".join(hcell(c) for c in cols)    + "       ║")
    print("║  " + "  ".join(f"{ocell(c):^8}" for c in cols) + "   ║")
    print("╠" + "═"*50 + "╣")

    il = r["ilgan"]
    st = r["strength"]
    print(f"║  일간: {il['cheongan']}({il['hanja']}) — {il['ohaeng']} {il['eumyang']}"
          f"  {st['label']:12}          ║")
    print(f"║  도움점수 {st['support']}  vs  소모점수 {st['drain']}"
          f"{'':20}║")
    print("╠" + "═"*50 + "╣")

    oh = r["ohaeng"]
    print("║  오행 분포:                                      ║")
    for o in OHAENG_LIST:
        v   = oh[o]
        bar = "█" * int(round(v)) + "░" * max(0, 5 - int(round(v)))
        tag = ""
        if o == r["yongsin"]:
            tag = " ← 용신★"
        elif o == r["heesin"]:
            tag = " ← 희신☆"
        elif o == r["gisin"]:
            tag = " ← 기신✗"
        elif o == r["gusin"]:
            tag = " ← 구신△"
        elif o == r.get("hansin"):
            tag = " ← 한신－"
        print(f"║    {OHAENG_HJ[o]}({o}) {bar} {v:.1f}{tag:10}          ║"[:54] + "║")
    print(f"║  용신★ {r['yongsin']}  희신☆ {r['heesin']}  "
          f"기신✗ {r['gisin']}  구신△ {r['gusin']}  한신－ {r.get('hansin','?')}"
          f"{'':8}║")
    print("╠" + "═"*50 + "╣")

    # 대운
    print(f"║  대운 ({dw['direction']}, {dw['start_age']}세 시작){'':27}║")
    print("║  " + "  ".join(f"{d['ganji']:^4}" for d in dw["list"][:8]) + "          ║")
    print("║  " + "  ".join(f"{d['age']:^4.0f}" for d in dw["list"][:8]) + "세         ║")
    print("╠" + "═"*50 + "╣")

    # 세운
    print("║  세운 (올해~)                                    ║")
    for s in sw[:5]:
        yg = r["yongsin"]
        yg_h = r["heesin"]
        ys_hit = (s["stem_ohaeng"] == yg or s["branch_ohaeng"] == yg)
        hs_hit = (s["stem_ohaeng"] == yg_h or s["branch_ohaeng"] == yg_h)
        tag = " ★용신년" if ys_hit else (" ☆희신년" if hs_hit else "")
        print(f"║    {s['year']}년({s['age']}세) {s['ganji']}/{s['hanja']}"
              f" {s['stem_ohaeng']}/{s['branch_ohaeng']}{tag:10}{'':4}║"[:54] + "║")
    print("╠" + "═"*50 + "╣")

    if r["note"]:
        print(f"║  ※ {r['note']:44}║")
        print("╠" + "═"*50 + "╣")
    print("╚" + "═"*50 + "╝")

# ══════════════════════════════════════════════════════════
# 9. 대화형 실행
# ══════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("\n한국 타로 × 사주 계산기")
    print("─" * 40)
    try:
        y  = int(input("태어난 연도 (예: 1990): ").strip())
        m  = int(input("월 (1~12): ").strip())
        d  = int(input("일 (1~31): ").strip())
        t  = input("시간 (예: 07:30, 모르면 Enter): ").strip()
        if t:
            hh, mm = (t.split(":") + ["0"])[:2]
            hour, minute = int(hh), int(mm)
        else:
            hour, minute = None, 0
        g  = input("성별 (M=남자 / F=여자): ").strip().upper() or "M"
        ct = input("출생 도시 (예: 뉴욕, Los Angeles, Enter=서울): ").strip() or "서울"

        result = calculate_saju(y, m, d, hour, minute,
                                gender=g, city=ct,
                                sewoon_years=10, daewoon_count=10)
        print_result(result)

    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"\n오류: {e}")
