# 🌤 Japan Weather Data Analysis

日本の気象データをPythonで分析・可視化するプロジェクトです。

---

## 概要 / Overview

東京の気象データ（気温・降水量・湿度）を読み込み、以下の分析を行います。

- 年間気温推移グラフ（最高・最低・平均）
- 月別降水量の棒グラフ
- 季節別気温の箱ひげ図
- 気温と湿度の相関散布図

## 分析結果 / Results

![Weather Analysis Chart](charts/weather_analysis.png)

---

## 使用技術 / Tech Stack

| ライブラリ | 用途 |
|-----------|------|
| ![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white) | プログラミング言語 |
| ![Pandas](https://img.shields.io/badge/Pandas-2.0+-150458?style=flat&logo=pandas) | データ処理・集計 |
| ![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7+-11557c?style=flat) | データ可視化 |
| ![NumPy](https://img.shields.io/badge/NumPy-1.24+-013243?style=flat&logo=numpy) | 数値計算 |

---

## ファイル構成 / Project Structure

```
weather-analysis/
├── weather_analysis.py   # メインスクリプト
├── requirements.txt      # 必要ライブラリ
├── README.md             # このファイル
├── data/
│   └── weather_sample.csv   # サンプルデータ（自動生成）
└── charts/
    └── weather_analysis.png  # 出力グラフ
```

---

## 実行方法 / How to Run

### 1. リポジトリをクローン

```bash
git clone https://github.com/YOUR_USERNAME/weather-analysis.git
cd weather-analysis
```

### 2. ライブラリをインストール

```bash
pip install -r requirements.txt
```

### 3. スクリプトを実行

```bash
python weather_analysis.py
```

### 4. 自分のCSVデータを使う場合

`data/` フォルダに以下の形式のCSVを置き、コード内の `load_data()` にパスを渡してください。

```csv
date,temp_max,temp_min,temp_avg,precipitation,humidity
2024-01-01,8.5,2.1,5.3,0.0,55.2
2024-01-02,7.2,1.8,4.5,3.2,68.0
...
```

---

## 学んだこと / What I Learned

- **Pandas** を使ったCSVデータの読み込み・集計・月別グループ化
- **Matplotlib** による複数グラフの配置（subplots）と装飾
- **NumPy** を使った季節パターンのシミュレーション
- データの前処理（欠損値の扱い、型変換）
- GitHub への公開手順（README・ライセンス・フォルダ構成）

---

## 今後の改善予定 / Future Plans

- [ ] 気象庁の実データをAPIで取得する機能を追加
- [ ] 複数都市の比較分析
- [ ] Seabornを使ったより高度な可視化
- [ ] 月次レポートの自動生成（PDF出力）

---

## 作者 / Author

**Hein** — Myanmar出身、日本在住  
Python / Data Analysis を学習中 | ITパスポート取得目標  

[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=flat&logo=github)](https://github.com/YOUR_USERNAME)

---

## ライセンス / License

MIT License — 自由に使用・改変してください。
