import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
from statsmodels.nonparametric.smoothers_lowess import lowess

X = "Release Date"
Y = "Metacritic"


def format_df(df):
    df = pd.read_csv("data.csv")
    
    new_df = df.copy()

    new_df["Release Date"] = pd.to_datetime(df["Release Date"])
    new_df["Release Date"] = new_df["Release Date"].dt.strftime("%Y%m%d").astype(int)

    return new_df


def correlation(df):
    corr = df[[X, Y]].corr()
    print(corr)


def scatterplot_with_lowess(df):
    sns.set_theme(style="whitegrid")

    lowess_data = lowess(df[Y], df[X], frac=0.3, it=5)

    lowess_x = lowess_data[:, 0]
    lowess_y = lowess_data[:, 1]

    sns.scatterplot(data=df, x=X, y=Y)
    plt.plot(lowess_x, lowess_y, color="red", label="LOWESS")

    plt.legend()
    plt.title("Metacritic Ratings with LOWESS Curve")
    plt.show()


if __name__ == "__main__":
    df = format_df(pd.read_csv("data.csv"))
    scatterplot_with_lowess(df)
