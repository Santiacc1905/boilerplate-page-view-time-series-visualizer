import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Importar datos (asegurando parsear las fechas e indexar por 'date')
df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=['date'], index_col='date')

# Limpiar datos (filtrar el 2.5% inferior y el 2.5% superior)
df = df[
    (df['value'] >= df['value'].quantile(0.025)) &
    (df['value'] <= df['value'].quantile(0.975))
]

def draw_line_plot():
    # Usar una copia de los datos
    df_line = df.copy()

    fig, ax = plt.subplots(figsize=(15, 5))
    ax.plot(df_line.index, df_line['value'], color='red', linewidth=1)

    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    # Guardar imagen y retornar fig (no modificar estas dos líneas)
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    # Copiar y modificar datos para el gráfico de barras mensual
    df_bar = df.copy()
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month_name()

    # Agrupar por año y mes, calcular promedio y pivotar
    df_bar = df_bar.groupby(['year', 'month'])['value'].mean().unstack()

    # Ordenar los meses cronológicamente
    months_order = [
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ]
    df_bar = df_bar[months_order]

    # Dibujar gráfico de barras
    fig = df_bar.plot(kind='bar', figsize=(10, 8), legend=True).figure
    ax = fig.axes[0]
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.legend(title='Months')

    # Guardar imagen y retornar fig
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    # Preparar datos para los box plots (ya viene en el boilerplate)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    # Ordenar los meses comenzando en Jan
    df_box['month_num'] = df_box['date'].dt.month
    df_box = df_box.sort_values('month_num')

    # Dibujar los box plots usando Seaborn
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    # Primer gráfico: Tendencia anual
    sns.boxplot(x='year', y='value', data=df_box, ax=axes[0])
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')

    # Segundo gráfico: Estacionalidad mensual
    sns.boxplot(x='month', y='value', data=df_box, ax=axes[1])
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')

    # Guardar imagen y retornar fig
    fig.savefig('box_plot.png')
    return fig