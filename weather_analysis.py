"""
weather_analysis.py
日本の気象データを分析・可視化するスクリプト
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
import os

plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False


def generate_sample_data():
    """東京の気象サンプルデータを生成する"""
    np.random.seed(42)
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
    n = len(dates)

    day_of_year = np.arange(n)
    base_temp = 15 + 15 * np.sin(2 * np.pi * (day_of_year - 80) / 365)
    temp_max = base_temp + np.random.normal(5, 2, n)
    temp_min = base_temp + np.random.normal(-5, 2, n)
    temp_avg = (temp_max + temp_min) / 2

    rain_prob = 0.3 + 0.3 * np.sin(2 * np.pi * (day_of_year - 120) / 365)
    rain_prob = np.clip(rain_prob, 0.1, 0.7)
    rain = np.where(np.random.random(n) < rain_prob, np.random.exponential(8, n), 0)

    humidity = 55 + 25 * np.sin(2 * np.pi * (day_of_year - 130) / 365)
    humidity += np.random.normal(0, 5, n)
    humidity = np.clip(humidity, 20, 100)

    return pd.DataFrame({
        'date': dates,
        'temp_max': temp_max.round(1),
        'temp_min': temp_min.round(1),
        'temp_avg': temp_avg.round(1),
        'precipitation': rain.round(1),
        'humidity': humidity.round(1)
    })


def load_data(filepath=None):
    """CSVファイルまたはサンプルデータを読み込む"""
    if filepath and os.path.exists(filepath):
        df = pd.read_csv(filepath, parse_dates=['date'])
        print(f"CSV読み込み: {filepath}")
    else:
        print("サンプルデータを使用します（東京 2024年）")
        df = generate_sample_data()

    df['month'] = df['date'].dt.month
    df['season'] = df['month'].map({
        12: '冬', 1: '冬', 2: '冬',
        3: '春', 4: '春', 5: '春',
        6: '夏', 7: '夏', 8: '夏',
        9: '秋', 10: '秋', 11: '秋'
    })
    return df


def show_basic_stats(df):
    """基本統計量を表示する"""
    print("\n" + "="*50)
    print("  基本統計量")
    print("="*50)
    stats = df[['temp_max', 'temp_min', 'temp_avg', 'precipitation', 'humidity']].describe()
    stats.columns = ['最高気温', '最低気温', '平均気温', '降水量', '湿度']
    print(stats.round(2).to_string())

    print("\n--- 月別平均気温 ---")
    months = ['1月','2月','3月','4月','5月','6月','7月','8月','9月','10月','11月','12月']
    for m, temp in df.groupby('month')['temp_avg'].mean().items():
        print(f"  {months[m-1]}: {temp:.1f}℃")

    print(f"\n年間降水量合計: {df['precipitation'].sum():.1f} mm")
    print(f"雨の日数: {(df['precipitation'] > 0).sum()} 日")


def create_charts(df, output_dir='charts'):
    """4種類の分析グラフを作成・保存する"""
    os.makedirs(output_dir, exist_ok=True)

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Tokyo Weather Analysis 2024', fontsize=16, fontweight='bold', y=0.98)

    # グラフ1: 気温推移
    ax1 = axes[0, 0]
    ax1.fill_between(df['date'], df['temp_min'], df['temp_max'], alpha=0.15, color='#1D9E75')
    ax1.plot(df['date'], df['temp_max'], color='#E24B4A', linewidth=0.8, alpha=0.7, label='Max')
    ax1.plot(df['date'], df['temp_min'], color='#378ADD', linewidth=0.8, alpha=0.7, label='Min')
    ax1.plot(df['date'], df['temp_avg'], color='#1D9E75', linewidth=1.5, label='Avg')
    ax1.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
    ax1.xaxis.set_major_locator(mdates.MonthLocator())
    ax1.set_ylabel('Temperature (°C)')
    ax1.set_title('Temperature Trend')
    ax1.legend(fontsize=8)
    ax1.grid(True, alpha=0.3)
    ax1.axhline(y=0, color='gray', linewidth=0.5, linestyle='--')

    # グラフ2: 月別降水量
    ax2 = axes[0, 1]
    monthly_rain = df.groupby('month')['precipitation'].sum()
    labels = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
    bars = ax2.bar(range(1, 13), monthly_rain.values, color='#534AB7', alpha=0.7, edgecolor='white')
    ax2.set_xticks(range(1, 13))
    ax2.set_xticklabels(labels, fontsize=8)
    ax2.set_ylabel('Precipitation (mm)')
    ax2.set_title('Monthly Precipitation')
    ax2.grid(True, alpha=0.3, axis='y')
    for bar, val in zip(bars, monthly_rain.values):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                 f'{val:.0f}', ha='center', va='bottom', fontsize=7)

    # グラフ3: 季節別箱ひげ図
    ax3 = axes[1, 0]
    season_order = ['春', '夏', '秋', '冬']
    season_labels = ['Spring', 'Summer', 'Autumn', 'Winter']
    season_data = [df[df['season'] == s]['temp_avg'].values for s in season_order]
    season_colors = ['#97C459', '#E24B4A', '#EF9F27', '#378ADD']
    bp = ax3.boxplot(season_data, patch_artist=True, labels=season_labels)
    for patch, color in zip(bp['boxes'], season_colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.6)
    ax3.set_ylabel('Avg Temperature (°C)')
    ax3.set_title('Temperature by Season')
    ax3.grid(True, alpha=0.3, axis='y')

    # グラフ4: 気温と湿度の散布図
    ax4 = axes[1, 1]
    sc = ax4.scatter(df['temp_avg'], df['humidity'], c=df['month'],
                     cmap='RdYlBu_r', alpha=0.4, s=15)
    plt.colorbar(sc, ax=ax4, label='Month')
    z = np.polyfit(df['temp_avg'], df['humidity'], 1)
    x_line = np.linspace(df['temp_avg'].min(), df['temp_avg'].max(), 100)
    ax4.plot(x_line, np.poly1d(z)(x_line), color='gray', linewidth=1.5, linestyle='--', label='Trend')
    ax4.set_xlabel('Avg Temperature (°C)')
    ax4.set_ylabel('Humidity (%)')
    ax4.set_title('Temperature vs Humidity')
    ax4.legend(fontsize=8)
    ax4.grid(True, alpha=0.3)

    plt.tight_layout()
    path = os.path.join(output_dir, 'weather_analysis.png')
    plt.savefig(path, dpi=150, bbox_inches='tight')
    print(f"\nグラフ保存: {path}")
    plt.close()
    return path


if __name__ == '__main__':
    print("Japan Weather Data Analysis")
    print("=" * 50)
    df = load_data()
    show_basic_stats(df)
    create_charts(df)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/weather_sample.csv', index=False)
    print("サンプルCSV保存: data/weather_sample.csv")
    print("\n分析完了！")
