# src/dashboard/border_config.py
"""
Comprehensive configuration for all Indian international borders
Data source: Survey of India, Ministry of Home Affairs
"""

# Complete border definitions with actual coordinates
INDIA_BORDERS = {
    "Pakistan": {
        "color": "#FF0000",
        "length_km": 3323,
        "states": ["Jammu & Kashmir", "Ladakh", "Punjab", "Rajasthan", "Gujarat"],
        "threat_level": "High",
        "strategic_importance": "Critical - LOC, Siachen, Desert Sectors",
        "coordinates": [
            # Kashmir & Ladakh (North)
            [35.5074, 74.3587],  # Siachen Glacier region
            [34.0836, 74.7973],  # Kashmir valley
            [33.2778, 75.3412],  # Jammu region
            [32.7266, 74.8570],  # Punjab border begins
            # Punjab Sector
            [31.6040, 74.5726],  # Wagah border
            [30.9010, 75.8573],  # Punjab-Rajasthan transition
            # Rajasthan (Thar Desert)
            [29.9988, 73.8880],
            [28.5000, 72.5000],
            [27.0238, 71.2167],  # Jaisalmer sector (critical)
            [26.2000, 70.5000],
            [25.3487, 69.6293],  # Barmer sector
            # Gujarat
            [24.0734, 68.7372],  # Kutch region
            [23.7337, 68.1688],  # Rann of Kutch (Sir Creek dispute)
        ],
        "center": [27.5, 72.0],
        "monitoring_priority": 1
    },
    "Bangladesh": {
        "color": "#00FF00",
        "length_km": 4096,
        "states": ["West Bengal", "Assam", "Meghalaya", "Tripura", "Mizoram"],
        "threat_level": "Medium",
        "strategic_importance": "High - Porous border, smuggling routes",
        "coordinates": [
            # West Bengal (South to North)
            [21.5500, 88.2000],  # Sundarbans region
            [23.0333, 88.6167],  # Petrapole crossing
            [24.0000, 88.8000],
            [25.0000, 89.2000],
            [26.1433, 89.9845],  # North Bengal
            # Assam
            [26.0000, 90.5000],
            [25.8000, 91.2000],
            [25.5000, 91.5000],
            # Meghalaya
            [25.5788, 91.8933],  # Dawki area
            [25.4670, 91.3662],
            # Tripura
            [23.8103, 91.2812],  # Agartala region
            [23.5000, 91.5000],
            # Mizoram
            [23.2329, 92.6677],
            [22.4707, 92.6719],  # Southern Mizoram
        ],
        "center": [24.5, 90.5],
        "monitoring_priority": 2
    },
    "Nepal": {
        "color": "#FFFF00",
        "length_km": 1751,
        "states": ["Uttarakhand", "Uttar Pradesh", "Bihar", "West Bengal", "Sikkim"],
        "threat_level": "Low",
        "strategic_importance": "Medium - Open border, trade routes",
        "coordinates": [
            # Uttarakhand (West)
            [30.0668, 80.2329],  # Western most point
            [29.8000, 80.5000],
            [29.3803, 80.5816],
            # Uttar Pradesh
            [28.6139, 81.2151],
            [27.8000, 82.5000],
            [27.4728, 83.2711],  # Sonauli crossing
            # Bihar
            [26.8467, 84.1235],
            [26.7500, 85.0000],
            [26.7271, 86.4541],  # Raxaul area
            # West Bengal/Sikkim
            [27.0238, 88.4543],
            [27.3000, 88.6000],
        ],
        "center": [28.0, 83.0],
        "monitoring_priority": 4
    },
    "Bhutan": {
        "color": "#FFA500",
        "length_km": 699,
        "states": ["Sikkim", "West Bengal", "Assam", "Arunachal Pradesh"],
        "threat_level": "Low",
        "strategic_importance": "Medium - Friendly nation, strategic location",
        "coordinates": [
            # Sikkim
            [27.3890, 88.8764],
            [27.2046, 89.5092],
            # West Bengal
            [26.8582, 89.3842],  # Phuentsholing
            [26.8467, 90.6346],
            # Assam
            [27.1004, 91.7362],
            # Arunachal Pradesh
            [27.3000, 92.0000],
            [27.5330, 92.3620],
        ],
        "center": [27.2, 90.5],
        "monitoring_priority": 5
    },
    "Myanmar": {
        "color": "#00FFFF",
        "length_km": 1643,
        "states": ["Arunachal Pradesh", "Nagaland", "Manipur", "Mizoram"],
        "threat_level": "Medium",
        "strategic_importance": "High - Insurgency, drug trafficking routes",
        "coordinates": [
            # Arunachal Pradesh
            [27.7172, 96.1951],
            [27.5000, 96.5000],
            [27.0844, 96.7682],
            # Nagaland
            [26.1584, 94.5624],
            [25.8000, 94.7000],
            # Manipur
            [25.0961, 94.9376],
            [24.6637, 93.9063],  # Moreh crossing
            [24.0000, 93.8000],
            # Mizoram
            [23.7307, 93.4890],
            [23.0894, 93.1368],
            [22.5000, 93.0000],
            [22.0869, 93.5535],
        ],
        "center": [25.0, 94.5],
        "monitoring_priority": 3
    },
    "China": {
        "color": "#FF00FF",
        "length_km": 3488,
        "states": ["Ladakh", "Himachal Pradesh", "Uttarakhand", "Sikkim", "Arunachal Pradesh"],
        "threat_level": "High",
        "strategic_importance": "Critical - LAC disputes, strategic passes",
        "coordinates": [
            # Ladakh
            [35.5000, 78.0000],  # Eastern Ladakh
            [34.5000, 79.0000],
            [33.5000, 79.5000],
            # Himachal Pradesh
            [32.5000, 78.5000],
            [31.5000, 78.0000],
            # Uttarakhand
            [30.8000, 79.5000],
            [30.5000, 80.0000],
            # Sikkim
            [28.0000, 88.5000],
            [27.8000, 88.8000],
            # Arunachal Pradesh
            [28.5000, 92.5000],
            [28.0000, 94.0000],
            [27.5000, 96.5000],
        ],
        "center": [31.0, 85.0],
        "monitoring_priority": 1
    },
    "Afghanistan": {
        "color": "#8B4513",
        "length_km": 106,
        "states": ["Ladakh"],
        "threat_level": "High",
        "strategic_importance": "Critical - Wakhan Corridor, strategic location",
        "coordinates": [
            [36.5000, 74.5000],
            [36.7000, 74.8000],
        ],
        "center": [36.6, 74.65],
        "monitoring_priority": 1
    },
    "Sri Lanka (Maritime)": {
        "color": "#4169E1",
        "length_km": 0,  # Maritime boundary
        "states": ["Tamil Nadu"],
        "threat_level": "Low",
        "strategic_importance": "Medium - Palk Strait, fishermen disputes",
        "coordinates": [
            # Palk Strait area (International Maritime Boundary Line)
            [9.9000, 79.5000],
            [9.8000, 79.6000],
            [9.7000, 79.7000],
            [9.5000, 79.8000],
            [9.3000, 79.9000],
            [9.1000, 80.0000],
        ],
        "center": [9.5, 79.8],
        "monitoring_priority": 6
    },
    "Andaman & Nicobar Islands (Maritime)": {
        "color": "#00CED1",
        "length_km": 0,  # Maritime boundary with Myanmar, Thailand, Indonesia
        "states": ["Andaman & Nicobar Islands"],
        "threat_level": "Medium",
        "strategic_importance": "High - Strategic location, EEZ monitoring, smuggling routes",
        "coordinates": [
            # Maritime boundaries around A&N Islands
            # Northern boundary with Myanmar
            [13.6500, 92.7500],
            [13.2000, 93.0000],
            [12.5000, 93.2000],
            # Eastern boundary with Thailand
            [11.5000, 94.0000],
            [10.5000, 94.5000],
            [9.5000, 94.8000],
            # Southern boundary with Indonesia
            [8.0000, 94.5000],
            [7.5000, 94.0000],
            [7.0000, 93.5000],
            [6.7455, 93.8270],  # Great Nicobar southernmost point
        ],
        "center": [10.0, 93.5],
        "monitoring_priority": 3
    },
    "Lakshadweep (Maritime)": {
        "color": "#20B2AA",
        "length_km": 0,  # Maritime boundary - Arabian Sea EEZ
        "states": ["Lakshadweep"],
        "threat_level": "Low",
        "strategic_importance": "Medium - Arabian Sea monitoring, fishing zones, naval surveillance",
        "coordinates": [
            # EEZ boundary around Lakshadweep archipelago
            [12.5000, 71.5000],
            [12.0000, 72.0000],
            [11.5000, 72.5000],
            [11.0000, 73.0000],
            [10.5000, 73.5000],
            [10.0000, 73.8000],
            [9.5000, 74.0000],
            [9.0000, 74.2000],
            [8.5000, 74.0000],
        ],
        "center": [10.5, 72.6],
        "monitoring_priority": 5
    }
}

# Strategic locations along all borders
STRATEGIC_POINTS = [
    # Pakistan Border
    {"name": "Wagah-Attari Border", "coords": [31.6040, 74.5726], "country": "Pakistan", "type": "Major Crossing", "priority": "High"},
    {"name": "Jaisalmer Sector", "coords": [27.0238, 71.2167], "country": "Pakistan", "type": "Desert Patrol", "priority": "Critical"},
    {"name": "Siachen Base", "coords": [35.5074, 76.3587], "country": "Pakistan", "type": "Military Base", "priority": "Critical"},
    {"name": "Kutch Border", "coords": [23.7337, 68.1688], "country": "Pakistan", "type": "Coastal Sector", "priority": "High"},
    {"name": "Pathankot Sector", "coords": [32.2733, 75.6530], "country": "Pakistan", "type": "Military Base", "priority": "High"},
    
    # Bangladesh Border
    {"name": "Petrapole-Benapole", "coords": [23.0333, 88.6167], "country": "Bangladesh", "type": "Major Crossing", "priority": "High"},
    {"name": "Dawki Border", "coords": [25.1892, 91.8933], "country": "Bangladesh", "type": "Trade Route", "priority": "Medium"},
    {"name": "Agartala Sector", "coords": [23.8103, 91.2812], "country": "Bangladesh", "type": "Border Town", "priority": "Medium"},
    {"name": "Hili Border", "coords": [25.6500, 88.7000], "country": "Bangladesh", "type": "Trade Point", "priority": "Medium"},
    
    # Nepal Border
    {"name": "Sonauli-Bhairahawa", "coords": [27.4728, 83.2711], "country": "Nepal", "type": "Major Crossing", "priority": "Medium"},
    {"name": "Raxaul-Birgunj", "coords": [26.9770, 84.8500], "country": "Nepal", "type": "Trade Route", "priority": "High"},
    {"name": "Sunauli Border", "coords": [27.2700, 83.1900], "country": "Nepal", "type": "Trade Point", "priority": "Medium"},
    
    # Bhutan Border
    {"name": "Phuentsholing-Jaigaon", "coords": [26.8582, 89.3842], "country": "Bhutan", "type": "Major Crossing", "priority": "Low"},
    {"name": "Gelephu Border", "coords": [26.8800, 90.4800], "country": "Bhutan", "type": "Trade Route", "priority": "Low"},
    
    # Myanmar Border
    {"name": "Moreh-Tamu", "coords": [24.4867, 94.0157], "country": "Myanmar", "type": "Trade Route", "priority": "High"},
    {"name": "Zokhawthar Border", "coords": [23.0000, 93.0500], "country": "Myanmar", "type": "Border Post", "priority": "Medium"},
    
    # China Border
    {"name": "Nathu La Pass", "coords": [27.3900, 88.8400], "country": "China", "type": "Mountain Pass", "priority": "Critical"},
    {"name": "Lipulekh Pass", "coords": [30.2000, 80.7500], "country": "China", "type": "Strategic Pass", "priority": "Critical"},
    {"name": "Pangong Tso", "coords": [33.7000, 78.9000], "country": "China", "type": "Disputed Area", "priority": "Critical"},
    {"name": "Galwan Valley", "coords": [34.9800, 78.7000], "country": "China", "type": "Disputed Area", "priority": "Critical"},
]

# Border security statistics (approximate)
BORDER_STATS = {
    "total_land_border_km": 15106,
    "total_coastline_km": 7516,
    "bsf_strength": 257000,  # Border Security Force
    "itbp_strength": 90000,   # Indo-Tibetan Border Police
    "assam_rifles_strength": 65000,
    "total_border_posts": 1400,
    "smart_fencing_km": 2000,  # Approximate smart fencing
}

# High-risk zones requiring enhanced monitoring
HIGH_RISK_ZONES = [
    {"name": "Kashmir LOC", "coords": [34.0, 74.5], "radius_km": 50, "risk_level": "Critical"},
    {"name": "Siachen Glacier", "coords": [35.5, 77.0], "radius_km": 30, "risk_level": "Critical"},
    {"name": "Thar Desert Sector", "coords": [27.0, 71.0], "radius_km": 100, "risk_level": "High"},
    {"name": "Rann of Kutch", "coords": [23.7, 68.5], "radius_km": 80, "risk_level": "High"},
    {"name": "Chicken's Neck (Siliguri)", "coords": [26.7, 88.4], "radius_km": 20, "risk_level": "High"},
    {"name": "Myanmar Border", "coords": [24.5, 94.0], "radius_km": 150, "risk_level": "High"},
    {"name": "Eastern Ladakh LAC", "coords": [34.0, 79.0], "radius_km": 200, "risk_level": "Critical"},
    {"name": "Arunachal Pradesh LAC", "coords": [28.0, 93.0], "radius_km": 250, "risk_level": "Critical"},
    {"name": "Andaman Sea EEZ", "coords": [10.0, 93.5], "radius_km": 300, "risk_level": "High"},
    {"name": "Lakshadweep EEZ", "coords": [10.5, 72.6], "radius_km": 200, "risk_level": "Medium"},
    {"name": "Palk Strait", "coords": [9.5, 79.8], "radius_km": 50, "risk_level": "Medium"},
]
