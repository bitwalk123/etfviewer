import matplotlib as mpl
import mplfinance as mpf
import pandas as pd
import yfinance as yf
from matplotlib import (
    font_manager as fm,
    ticker,
)
from matplotlib.backends.backend_qtagg import (
    FigureCanvasQTAgg as FigureCanvas,
)
from matplotlib.figure import Figure

from structs.res import AppRes


class CandleStickCharts(FigureCanvas):
    def __init__(self, res: AppRes):
        # 親クラスの初期化に必要な Figure インスタンスを生成
        self.fig = Figure()
        super().__init__(self.fig)
        self.res = res
        self.setMinimumWidth(1000)
        self.setMinimumHeight(800)

        # フォント設定（等幅フォント）
        fm.fontManager.addfont(res.path_monospace)
        font_prop = fm.FontProperties(fname=res.path_monospace)
        mpl.rcParams["font.family"] = font_prop.get_name()
        mpl.rcParams["font.size"] = 12

    def plot(self, name_idx: str):
        """
        ローソク足チャートの作成
        :param name_idx: インデックス名
        :return:
        """
        self.remove_axes()  # 軸の消去

        list_info = self.prep_data(name_idx)
        n = len(list_info)

        ax = dict()
        axes = self.fig.subplots(n, 1)
        for i, axis in enumerate(axes):
            ax[i] = axis
            ax[i].grid()
            ax[i].yaxis.set_major_formatter(
                ticker.StrMethodFormatter("{x:>6,.0f}")
            )

        for i, dict_info in enumerate(list_info):
            df = dict_info["df"]
            apds = [
                mpf.make_addplot(
                    df["mm100"],
                    width=0.75,
                    label="100d",
                    ax=ax[i],
                ),
                mpf.make_addplot(
                    df["mm200"],
                    width=0.75,
                    label="200d",
                    ax=ax[i],
                ),
                mpf.make_addplot(
                    df["mm300"],
                    width=0.75,
                    label="300d",
                    ax=ax[i],
                ),
            ]
            mpf.plot(
                df,
                type="candle",
                style="default",
                addplot=apds,
                datetime_format="%m/%d",
                xrotation=0,
                update_width_config=dict(candle_linewidth=0.75),
                show_nontrading=True,  # 営業日以外（データがない日）もX軸に表示
                ax=ax[i],
            )
            ax[i].legend(
                title="moving median",
                title_fontsize=6,
                fontsize=6,
            )
            ax[i].set_title(dict_info["title"])
        self.fig.tight_layout()  # 余白をタイトに
        self.fig.canvas.draw()  # 表示を更新

    def prep_data(self, name_idx: str) -> list[dict]:
        list_info = list()
        for i, symbol in enumerate(self.res.dict_etf[name_idx]):
            dict_info = dict()
            yticker = yf.Ticker(symbol)

            # 四本値データ
            df0 = yticker.history(period="2y", interval="1d")
            df0.index = df0.index.tz_localize(None)
            df0["mm100"] = df0["Close"].rolling(100).median()
            df0["mm200"] = df0["Close"].rolling(200).median()
            df0["mm300"] = df0["Close"].rolling(300).median()

            if i == 0:
                df = df0.tail(100).copy()
                dt_start = df.index[0]
            else:
                df = df0[dt_start <= df0.index]  # type: ignore

            dict_info["df"] = df


            # チャートのタイトル文字列
            yf_info = yticker.info
            if "longName" in yf_info:
                dict_info["title"] = f"{yf_info['longName']} ({symbol})"
            elif "shortName" in yf_info:
                dict_info["title"] = f"{yf_info['shortName']} ({symbol})"
            else:
                dict_info["title"] = f"{symbol}"

            list_info.append(dict_info)
        return list_info

    def remove_axes(self):
        """
        Figure に追加されている Axes を削除
        """
        for ax in list(self.fig.axes):
            ax.remove()
