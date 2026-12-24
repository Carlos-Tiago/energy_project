
# Enables downloading of solar radiation data from the Copernicus Atmosphere Monitoring Service (CAMS) API.
# https://ads.atmosphere.copernicus.eu/requests?tab=all
#
# Data i stored as a csv file


import cdsapi

dataset = "cams-solar-radiation-timeseries"
request = {
    "sky_type": "observed_cloud",
    "location": {"longitude": 5.1108, "latitude": 52.40294},
    "altitude": ["-999"],
    "date": ["2006-12-20/2026-12-20"],
    "time_step": "1hour",
    "time_reference": "universal_time",
    "data_format": "csv"
}

client = cdsapi.Client()
client.retrieve(dataset, request).download()
