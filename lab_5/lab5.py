import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide", page_title="Аналіз даних VHI")

@st.cache_data
def load_data():
  df = pd.read_csv('vhi_data.csv')
  return df

df = load_data()

DEFAULTS = {
  'index': 'VHI',
  'region': df['region_Name'].unique()[0],
  'weeks': (int(df['week'].min()), int(df['week'].max())),
  'years': (int(df['year'].min()), int(df['year'].max())),
  'sort_asc': False,
  'sort_desc': False
}

for key, val in DEFAULTS.items():
  if key not in st.session_state:
    st.session_state[key] = val

def reset_filters():
  for key, val in DEFAULTS.items():
    st.session_state[key] = val

col_sidebar, col_main = st.columns([1, 3])

with col_sidebar:
  st.header("Фільтри")
  index_choice = st.selectbox("Часовий ряд:", ['VCI', 'TCI', 'VHI'], key='index')
  region_choice = st.selectbox("Область:", df['region_Name'].unique(), key='region')
  week_range = st.slider("Тижні:",int(df['week'].min()), int(df['week'].max()),key='weeks')
  year_range = st.slider("Роки:",int(df['year'].min()), int(df['year'].max()),key='years')
  st.subheader("Сортувати за:")
  sort_asc = st.checkbox("Зростанням", key='sort_asc')
  sort_desc = st.checkbox("Спаданням", key='sort_desc')
  if sort_asc and sort_desc:
    st.warning("Вибрано обидва сортування; буде використано за зростанням")
  st.button("Скинути фільтри", on_click=reset_filters)

filtered_df = df[
  (df['region_Name'] == region_choice) &
  (df['week'] >= week_range[0]) & (df['week'] <= week_range[1]) &
  (df['year'] >= year_range[0]) & (df['year'] <= year_range[1])
]

if sort_asc:
  filtered_df = filtered_df.sort_values(by=index_choice, ascending=True)
elif sort_desc:
  filtered_df = filtered_df.sort_values(by=index_choice, ascending=False)

with col_main:
  st.title(f"Аналіз {index_choice} для {region_choice}")
  
  tab_table, tab_chart, tab_compare = st.tabs(["Таблиця", "Часовий ряд", "Порівняння областей"])
  
  with tab_table:
    st.subheader("Фільтровані дані")
    st.dataframe(filtered_df, use_container_width=True)
  
  with tab_chart:
    st.subheader(f"Динаміка {index_choice} (Тижні: {week_range[0]}-{week_range[1]})")
    if not filtered_df.empty:
      fig = px.line(filtered_df.sort_values(['year', 'week']),x='year', y=index_choice, color='week')
      st.plotly_chart(fig, use_container_width=True)
    else:
      st.info("Немає даних")

  with tab_compare:
    st.subheader(f"Порівняння {index_choice} по областям")
    compare_df = df[(df['week'] >= week_range[0]) & (df['week'] <= week_range[1]) &
      (df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]
    avg_compare = compare_df.groupby('region_Name')[index_choice].mean().reset_index()
    avg_compare = avg_compare.sort_values(by=index_choice, ascending=False)
    avg_compare['Is_Selected'] = avg_compare['region_Name'] == region_choice

    fig_compare = px.bar(avg_compare, x='region_Name', y=index_choice, color='Is_Selected', title=f"Середнє {index_choice} за вибраний період")
    st.plotly_chart(fig_compare, use_container_width=True)