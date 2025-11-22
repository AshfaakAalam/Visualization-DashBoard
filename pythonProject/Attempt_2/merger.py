import pandas as pd
faculty = pd.read_csv("faculty_links.csv")
scholar = pd.read_csv("scholar_data.csv")

final = faculty.merge(scholar, on="Faculty Name", how="left")
final.to_csv("final_data.csv", index=False)

print("CSV Files Merged.")