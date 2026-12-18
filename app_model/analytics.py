class RepositoryAnalytics:
    def __init__(self, df):
        self.df = df

    def total_records(self):
        return len(self.df)

    def average(self, column):
        return self.df[column].mean()

    def highest(self, column):
        return self.df[column].max()