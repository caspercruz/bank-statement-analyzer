import matplotlib.pyplot as plt

def plot_data(category_summary):
    category_summary.plot(kind='bar')
    plt.title("Spending by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.tight_layout()
    plt.show()