import arcpy


arcpy.conversion.GPXtoFeatures(r'c:\\GPX_Files\\Hike.gpx', 'c:\\gisData\\Hike.shp', 'POINTS')