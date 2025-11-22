import pandas as pd
from scholarly import scholarly

df = pd.read_csv("faculty_links.csv")

names = []
affiliations = []
interests = []
citations_all = []
citations_5yrs = []
h_index_all = []
h_index_5yrs = []
i10_all = []
i10_5yrs = []
publications_list = []

for idx, row in df.iterrows():
    name = row["Faculty Name"]
    url = row["Google Scholar URL"]

    try:
        user_id = url.split("user=")[1].split("&")[0]

        print("Scraping:", name)

        author = scholarly.search_author_id(user_id)
        author_filled = scholarly.fill(author)

        names.append(name)
        affiliations.append(author_filled.get("affiliation", ""))
        interests.append(", ".join(author_filled.get("interests", [])))

        citations_all.append(author_filled["citedby"])
        citations_5yrs.append(author_filled["citedby5y"])

        h_index_all.append(author_filled["hindex"])
        h_index_5yrs.append(author_filled["hindex5y"])

        i10_all.append(author_filled["i10index"])
        i10_5yrs.append(author_filled["i10index5y"])

        pubs = [p["bib"].get("title", "") for p in author_filled["publications"]]
        publications_list.append("; ".join(pubs))

    except Exception as e:
        print("Error for:", name, e)
        names.append(name)
        affiliations.append("")
        interests.append("")
        citations_all.append("")
        citations_5yrs.append("")
        h_index_all.append("")
        h_index_5yrs.append("")
        i10_all.append("")
        i10_5yrs.append("")
        publications_list.append("")



output = pd.DataFrame({
    "Faculty Name": names,
    "Affiliation": affiliations,
    "Research Interests": interests,
    "Citations (All)": citations_all,
    "Citations (5 Years)": citations_5yrs,
    "H-index (All)": h_index_all,
    "H-index (5 Years)": h_index_5yrs,
    "i10-index (All)": i10_all,
    "i10-index (5 Years)": i10_5yrs,
    "Publications": publications_list
})

output.to_csv("scholar_data.csv", index=False)
print("\nScraping Completed! Saved as csv file.")
