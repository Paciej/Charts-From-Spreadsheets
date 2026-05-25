from src.processing import load_raw, clean_basic, count_by_age, count_by_education
from src.visualization import setup_style, plot_bar, plot_pie

setup_style()

df = load_raw("data/responses.csv")
df = clean_basic(df)

# wykres słupkowy wieku
age_counts = count_by_age(df)
plot_bar(age_counts, "output/charts/age_bar.png", title="Wiek respondentów")

# wykres kołowy wykształcenia
edu_counts = count_by_education(df)
plot_pie(edu_counts, "output/charts/education_pie.png", title="Najwyższe wykształcenie")