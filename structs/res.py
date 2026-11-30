class AppRes:
    dict_etf: dict = {
        "Standard & Poor's 500 Stock Index": ["^GSPC", "1655.T", "452A.T"],
        "NASDAQ-100 Index": ["^NDX", "2840.T", "563A.T"],
        "PHLX Semiconductor Sector Index": ["^SOX", "2243.T"],
    }
    dir_image: str = "images"
    path_monospace: str = "fonts/RictyDiminished-Regular.ttf"

    def get_list_etf(self) -> list:
        return list(self.dict_etf.keys())
