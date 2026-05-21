
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

st.title("📸 Instagram Reach Analysis")

df = pd.read_csv("Instagram data.csv", encoding="latin1")

# Correlation Heatmap
st.subheader("📊 Correlation Between Metrics")
fig1, ax1 = plt.subplots(figsize=(10, 6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm", ax=ax1)
st.pyplot(fig1)

# Likes vs Impressions
st.subheader("❤️ Likes vs 📈 Impressions")
fig2, ax2 = plt.subplots()
sns.scatterplot(data=df, x="Impressions", y="Likes", ax=ax2)
st.pyplot(fig2)

# Top 10 by Follows
st.subheader("👥 Top 10 Posts by Follows")
top_follows = df.sort_values("Follows", ascending=False).head(10)
fig3, ax3 = plt.subplots(figsize=(10, 6))
sns.barplot(data=top_follows, x="Follows", y="Caption", ax=ax3)
st.pyplot(fig3)

st.success("✅ Key Insight: Reach and likes are correlated, but meaningful captions lead to more follows!")
