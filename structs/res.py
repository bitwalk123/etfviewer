class AppRes:
    dict_etf: dict = {
        "S&P 500": ["^GSPC", "1655.T"]
    }

    def get_list_etf(self) -> list:
        return list(self.dict_etf.keys())
