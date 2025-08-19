import os
import arcpy

source_dir = r"C:\Users\olive\Downloads"
target_dir = r"C:\Users\olive\Documents\ArcGIS\Projects\Zabka"


filenames = os.listdir(source_dir)
filenames = [source_dir + "\\" + filename for filename in filenames if filename[-4:] == ".gpx"]
print(filenames)

for counter, filename in enumerate(filenames):
    arcpy.conversion.GPXtoFeatures(filename, f'{target_dir}\\{counter}.shp', 'TRACKS_AS_LINES')
