def add_bar_values(ax):
    for p in ax.patches:
        height = p.get_height()
        if height > 0:
            ax.text(p.get_x() + p.get_width()/2, height + 5, int(height), ha='center', fontweight='bold')

def update_surv_values(df):
    df_surv_plot = df.copy()

    df_surv_plot["Survival_Label"] = (
        df_surv_plot["Survived"]
        .astype(int)
        .map({0: "No", 1: "Yes"})
    )
    
    return df_surv_plot