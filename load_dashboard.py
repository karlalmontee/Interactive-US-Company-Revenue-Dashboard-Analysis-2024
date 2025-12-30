import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Dash, html, dcc, callback, Output, Input
import dash_bootstrap_components as dbc

df = pd.read_csv('data/largest_us_companies_cleaned.csv')

app = Dash(__name__, external_stylesheets=[dbc.themes.DARKLY])
app.title = "US Companies Dashboard"

COLORS = {
    'primary': '#3498db',
    'secondary': '#2ecc71',
    'accent': '#e74c3c',
    'background': '#1a1a2e',
    'card': '#16213e',
    'text': '#ffffff'
}

industries = ['All'] + sorted(df['Industry'].unique().tolist())

card_style = {
    'backgroundColor': COLORS['card'],
    'borderRadius': '10px',
    'padding': '20px',
    'marginBottom': '20px',
    'boxShadow': '0 4px 6px rgba(0, 0, 0, 0.3)'
}

SVG_ICONS = {
    'building': '''<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="2" width="16" height="20" rx="2" ry="2"></rect><path d="M9 22v-4h6v4"></path><path d="M8 6h.01"></path><path d="M16 6h.01"></path><path d="M12 6h.01"></path><path d="M12 10h.01"></path><path d="M12 14h.01"></path><path d="M16 10h.01"></path><path d="M16 14h.01"></path><path d="M8 10h.01"></path><path d="M8 14h.01"></path></svg>''',
    'dollar': '''<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="1" x2="12" y2="23"></line><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>''',
    'trending': '''<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"></polyline><polyline points="17 6 23 6 23 12"></polyline></svg>''',
    'users': '''<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M23 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path></svg>'''
}

def create_kpi_card(title, value, icon_name):
    icon_display = {
        'building': '',
        'dollar': '',
        'trending': '',
        'users': ''
    }
    
    return dbc.Card(
        dbc.CardBody([
            html.Div([
                html.Div(
                    icon_display.get(icon_name, '●'),
                    style={
                        'fontSize': '2.5rem',
                        'color': '#6c757d',
                        'fontWeight': 'bold',
                        'lineHeight': '1'
                    }
                ),
                html.H4(title, className='text-muted mt-2', style={'fontSize': '0.9rem'}),
                html.H2(value, className='text-white', style={'fontWeight': 'bold'})
            ], className='text-center')
        ]),
        style={'backgroundColor': COLORS['card'], 'border': 'none', 'borderRadius': '15px'},
        className='h-100'
    )

# Custom CSS for dropdown
app.index_string = '''
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>{%title%}</title>
        {%favicon%}
        {%css%}
        <style>
            .Select-menu-outer {
                background-color: #2d3436 !important;
                color: white !important;
            }
            .Select-option {
                background-color: #2d3436 !important;
                color: white !important;
            }
            .Select-option:hover {
                background-color: #3d4446 !important;
            }
            .Select-control {
                background-color: #2d3436 !important;
            }
            .Select-value-label {
                color: white !important;
            }
            .Select-placeholder {
                color: white !important;
            }
            .table-custom,
            .table-custom thead,
            .table-custom thead th,
            .table-custom tbody,
            .table-custom tbody tr,
            .table-custom tbody td {
                background-color: #16213e !important;
                color: white !important;
            }
            .table-custom tbody tr:nth-of-type(odd) td {
                background-color: #16213e !important;
            }
            .table-custom tbody tr:nth-of-type(even) td {
                background-color: #16213e !important;
            }
            .table-custom tbody tr:hover td {
                background-color: #1e2a3a !important;
            }
            .table-custom td,
            .table-custom th {
                border: 1px solid white !important;
            }
            .table-striped tbody tr:nth-of-type(odd) {
                background-color: #16213e !important;
            }
            .chart-scroll-container {
                height: 100%;
                overflow-y: auto;
                overflow-x: hidden;
            }
            .chart-scroll-container::-webkit-scrollbar {
                width: 8px;
            }
            .chart-scroll-container::-webkit-scrollbar-track {
                background: rgba(255, 255, 255, 0.05);
                border-radius: 4px;
            }
            .chart-scroll-container::-webkit-scrollbar-thumb {
                background: rgba(255, 255, 255, 0.3);
                border-radius: 4px;
            }
            .chart-scroll-container::-webkit-scrollbar-thumb:hover {
                background: rgba(255, 255, 255, 0.5);
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
'''

app.layout = dbc.Container([
    dbc.Row([
        dbc.Col([
            html.H1("Largest US Companies by Revenue", 
                   className='text-center text-white mb-2',
                   style={'fontWeight': 'bold', 'paddingTop': '20px', 'letterSpacing': '1px'}),
            html.P("Interactive Dashboard - Data sourced from Wikipedia", 
                  className='text-center text-muted mb-4')
        ])
    ]),
    
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    dbc.Row([
                        dbc.Col([
                            html.Label("Select Industries", className='text-white mb-2'),
                            dcc.Dropdown(
                                id='industry-filter',
                                options=[{'label': i, 'value': i} for i in industries],
                                value=['All'],
                                multi=True,
                                clearable=False,
                                style={
                                    'backgroundColor': '#2d3436',
                                    'color': '#ffffff'
                                },
                                className='custom-dropdown'
                            )
                        ], md=4),
                        dbc.Col([
                            html.Label("Top N Companies", className='text-white mb-2'),
                            dcc.Slider(
                                id='top-n-slider',
                                min=5,
                                max=50,
                                step=5,
                                value=15,
                                marks={i: {'label': str(i), 'style': {'color': 'white'}} 
                                       for i in range(5, 55, 10)},
                            )
                        ], md=4),
                        dbc.Col([
                            html.Label("Revenue Growth Filter (%)", className='text-white mb-2'),
                            dcc.RangeSlider(
                                id='growth-filter',
                                min=-50,
                                max=100,
                                step=5,
                                value=[-50, 100],
                                marks={i: {'label': f'{i}%', 'style': {'color': 'white'}} 
                                       for i in range(-50, 101, 25)},
                            )
                        ], md=4),
                    ])
                ])
            ], style={'backgroundColor': COLORS['card'], 'border': 'none', 'borderRadius': '15px'})
        ])
    ], className='mb-4'),
    
    dbc.Row([
        dbc.Col(id='kpi-total-companies', md=3),
        dbc.Col(id='kpi-total-revenue', md=3),
        dbc.Col(id='kpi-avg-growth', md=3),
        dbc.Col(id='kpi-total-employees', md=3),
    ], className='mb-4'),
    
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Top Companies by Revenue", className='text-white mb-3', style={'fontWeight': '600'}),
                    html.Div([
                        dcc.Graph(id='revenue-bar-chart', config={'displayModeBar': False})
                    ], className='chart-scroll-container', style={'height': '400px'})
                ])
            ], style={'backgroundColor': COLORS['card'], 'border': 'none', 'borderRadius': '15px'})
        ], md=6),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Industry Revenue Distribution", className='text-white mb-3', style={'fontWeight': '600'}),
                    dcc.Graph(id='industry-treemap')
                ])
            ], style={'backgroundColor': COLORS['card'], 'border': 'none', 'borderRadius': '15px'})
        ], md=6),
    ], className='mb-4'),
    
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Revenue vs Growth Analysis", className='text-white mb-3', style={'fontWeight': '600'}),
                    dcc.Graph(id='scatter-plot')
                ])
            ], style={'backgroundColor': COLORS['card'], 'border': 'none', 'borderRadius': '15px'})
        ], md=6),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Top Industries by Metrics", className='text-white mb-3', style={'fontWeight': '600'}),
                    dcc.Graph(id='grouped-bar-chart')
                ])
            ], style={'backgroundColor': COLORS['card'], 'border': 'none', 'borderRadius': '15px'})
        ], md=6),
    ], className='mb-4'),
    
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Top Companies by Employee Count", className='text-white mb-3', style={'fontWeight': '600'}),
                    dcc.Graph(id='employee-lollipop-chart')
                ])
            ], style={'backgroundColor': COLORS['card'], 'border': 'none', 'borderRadius': '15px'})
        ], md=6),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Industry Revenue Share", className='text-white mb-3', style={'fontWeight': '600'}),
                    dcc.Graph(id='donut-chart')
                ])
            ], style={'backgroundColor': COLORS['card'], 'border': 'none', 'borderRadius': '15px'})
        ], md=6),
    ], className='mb-4'),
    
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Company Data Table", className='text-white mb-3'),
                    html.Div(id='data-table')
                ])
            ], style={'backgroundColor': COLORS['card'], 'border': 'none', 'borderRadius': '15px'})
        ])
    ], className='mb-4'),
    
    dbc.Row([
        dbc.Col([
            html.Hr(style={'borderColor': '#444'}),
            html.P("Dashboard created with Plotly Dash | Data: Wikipedia", 
                  className='text-center text-muted')
        ])
    ])
    
], fluid=True, style={'backgroundColor': COLORS['background'], 'minHeight': '100vh', 'padding': '20px'})


@callback(
    [Output('kpi-total-companies', 'children'),
     Output('kpi-total-revenue', 'children'),
     Output('kpi-avg-growth', 'children'),
     Output('kpi-total-employees', 'children'),
     Output('revenue-bar-chart', 'figure'),
     Output('industry-treemap', 'figure'),
     Output('scatter-plot', 'figure'),
     Output('grouped-bar-chart', 'figure'),
     Output('employee-lollipop-chart', 'figure'),
     Output('donut-chart', 'figure'),
     Output('data-table', 'children')],
    [Input('industry-filter', 'value'),
     Input('top-n-slider', 'value'),
     Input('growth-filter', 'value')]
)
def update_dashboard(industries_selected, top_n, growth_range):
    filtered_df = df.copy()
    
    # Handle None or empty list
    if not industries_selected:
        industries_selected = ['All']
    
    # Filter by industry if not 'All'
    if 'All' not in industries_selected:
        filtered_df = filtered_df[filtered_df['Industry'].isin(industries_selected)]
    
    # Filter by growth range
    filtered_df = filtered_df[
        (filtered_df['Revenue growth'] >= growth_range[0]/100) & 
        (filtered_df['Revenue growth'] <= growth_range[1]/100)
    ]
    
    top_df = filtered_df.head(top_n)
    
    kpi_companies = create_kpi_card("Total Companies", f"{len(filtered_df)}", "building")
    kpi_revenue = create_kpi_card("Total Revenue", f"${filtered_df['Revenue (USD millions)'].sum():,.0f}M", "dollar")
    kpi_growth = create_kpi_card("Avg Growth", f"{filtered_df['Revenue growth'].mean()*100:.1f}%", "trending")
    kpi_employees = create_kpi_card("Total Employees", f"{filtered_df['Employees'].sum():,.0f}", "users")
    
    chart_template = 'plotly_dark'
    chart_bg = 'rgba(0,0,0,0)'
    
    revenue_fig = px.bar(
        top_df.sort_values('Revenue (USD millions)', ascending=True),
        x='Revenue (USD millions)',
        y='Name',
        orientation='h',
        color='Revenue (USD millions)',
        color_continuous_scale='Blues',
        text='Revenue (USD millions)'
    )
    revenue_fig.update_traces(texttemplate='$%{text:,.0f}M', textposition='outside')
    
    # Dynamic height: fit exactly when <= 15, expand when > 15 for scrolling
    if len(top_df) <= 15:
        chart_height = 400
    else:
        chart_height = len(top_df) * 30
    
    revenue_fig.update_layout(
        template=chart_template,
        paper_bgcolor=chart_bg,
        plot_bgcolor=chart_bg,
        showlegend=False,
        coloraxis_showscale=False,
        yaxis_title='',
        xaxis_title='Revenue (USD Millions)',
        height=chart_height,
        margin=dict(l=180, r=120, t=10, b=40),
        yaxis=dict(
            type='category'
        ),
        dragmode=False
    )
    
    industry_revenue = filtered_df.groupby('Industry')['Revenue (USD millions)'].sum().reset_index()
    
    treemap_fig = px.treemap(
        industry_revenue,
        path=['Industry'],
        values='Revenue (USD millions)',
        color='Revenue (USD millions)',
        color_continuous_scale='Teal',
        hover_data={'Revenue (USD millions)': ':,.0f'}
    )
    treemap_fig.update_traces(
        textinfo='label+value',
        texttemplate='<b>%{label}</b><br>$%{value:,.0f}M',
        textfont=dict(size=14, color='white'),
        marker=dict(line=dict(width=2, color='#1a1a2e'))
    )
    treemap_fig.update_layout(
        template=chart_template,
        paper_bgcolor=chart_bg,
        plot_bgcolor=chart_bg,
        height=400,
        coloraxis_showscale=False,
        margin=dict(l=0, r=0, t=0, b=0)
    )
    
    scatter_fig = px.scatter(
        top_df,
        x='Revenue (USD millions)',
        y='Revenue growth',
        size='Employees',
        color='Industry',
        hover_name='Name',
        size_max=60,
        hover_data={'Revenue (USD millions)': ':,.0f', 'Revenue growth': ':.2%', 'Employees': ':,.0f'}
    )
    scatter_fig.update_layout(
        template=chart_template,
        paper_bgcolor=chart_bg,
        plot_bgcolor=chart_bg,
        height=400,
        xaxis_title='Revenue (USD Millions)',
        yaxis_title='Revenue Growth',
        yaxis_tickformat='.1%',
        legend=dict(orientation='v', yanchor='top', y=1, xanchor='left', x=1.02, font=dict(size=10))
    )
    
    industry_summary = filtered_df.groupby('Industry').agg({
        'Revenue (USD millions)': 'sum',
        'Employees': 'sum',
        'Name': 'count'
    }).reset_index()
    industry_summary.columns = ['Industry', 'Total Revenue', 'Total Employees', 'Company Count']
    industry_summary = industry_summary.nlargest(min(top_n, len(industry_summary)), 'Total Revenue')
    
    grouped_bar_fig = go.Figure()
    grouped_bar_fig.add_trace(go.Bar(
        name='Revenue ($B)',
        x=industry_summary['Industry'],
        y=industry_summary['Total Revenue'] / 1000,
        marker_color='#3498db',
        text=industry_summary['Total Revenue'] / 1000,
        texttemplate='$%{text:.1f}B',
        textposition='outside'
    ))
    grouped_bar_fig.add_trace(go.Bar(
        name='Companies',
        x=industry_summary['Industry'],
        y=industry_summary['Company Count'],
        marker_color='#2ecc71',
        text=industry_summary['Company Count'],
        texttemplate='%{text}',
        textposition='outside',
        yaxis='y2'
    ))
    
    grouped_bar_fig.update_layout(
        template=chart_template,
        paper_bgcolor=chart_bg,
        plot_bgcolor=chart_bg,
        height=400,
        xaxis_title='',
        yaxis=dict(title='Revenue (Billions)', side='left'),
        yaxis2=dict(title='Number of Companies', side='right', overlaying='y'),
        barmode='group',
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1),
        xaxis=dict(
            tickangle=-45,
            type='category'
        ),
        margin=dict(l=60, r=60, t=80, b=100)
    )
    
    employee_top = top_df.nlargest(min(top_n, len(top_df)), 'Employees').sort_values('Employees', ascending=False)
    
    lollipop_fig = go.Figure()
    
    lollipop_fig.add_trace(go.Scatter(
        x=employee_top['Name'],
        y=employee_top['Employees'],
        mode='markers+text',
        marker=dict(
            size=14,
            color=employee_top['Employees'],
            colorscale='Greens',
            showscale=False,
            line=dict(width=2, color='white')
        ),
        text=employee_top['Employees'],
        texttemplate='%{text:,.0f}',
        textposition='top center',
        textfont=dict(size=9, color='white'),
        hovertemplate='<b>%{x}</b><br>Employees: %{y:,.0f}<extra></extra>'
    ))
    
    for idx, row in employee_top.iterrows():
        lollipop_fig.add_shape(
            type='line',
            x0=row['Name'], x1=row['Name'],
            y0=0, y1=row['Employees'],
            line=dict(color='#2ecc71', width=3)
        )
    
    lollipop_fig.update_layout(
        template=chart_template,
        paper_bgcolor=chart_bg,
        plot_bgcolor=chart_bg,
        showlegend=False,
        xaxis_title='',
        yaxis_title='Number of Employees',
        height=400,
        margin=dict(l=60, r=20, t=40, b=120),
        yaxis=dict(showgrid=True, gridcolor='#2d3436'),
        xaxis=dict(
            showgrid=False,
            tickangle=-45,
            type='category'
        )
    )
    
    industry_revenue_donut = filtered_df.groupby('Industry')['Revenue (USD millions)'].sum().reset_index()
    industry_revenue_donut = industry_revenue_donut.nlargest(8, 'Revenue (USD millions)')
    
    donut_fig = px.pie(
        industry_revenue_donut,
        values='Revenue (USD millions)',
        names='Industry',
        hole=0.5,
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    donut_fig.update_traces(
        textposition='inside',
        textinfo='percent',
        textfont_size=13,
        textfont_color='white',
        marker=dict(line=dict(color='#1a1a2e', width=2)),
        insidetextorientation='radial'
    )
    donut_fig.update_layout(
        template=chart_template,
        paper_bgcolor=chart_bg,
        plot_bgcolor=chart_bg,
        height=400,
        showlegend=True,
        legend=dict(
            orientation='v',
            yanchor='middle',
            y=0.5,
            xanchor='left',
            x=1.02,
            font=dict(size=11)
        ),
        annotations=[dict(text='Revenue<br>Share', x=0.5, y=0.5, font_size=16, showarrow=False, font_color='white')]
    )
    
    table_df = top_df[['Rank', 'Name', 'Industry', 'Revenue (USD millions)', 'Revenue growth', 'Employees', 'Headquarters']].head(20).copy()
    table_df['Revenue growth'] = (table_df['Revenue growth'] * 100).round(2).astype(str) + '%'
    table = dbc.Table.from_dataframe(
        table_df,
        striped=False,
        bordered=True,
        hover=True,
        responsive=True,
        class_name='table-sm table-custom'
    )
    
    return (kpi_companies, kpi_revenue, kpi_growth, kpi_employees,
            revenue_fig, treemap_fig, scatter_fig, grouped_bar_fig, 
            lollipop_fig, donut_fig, table)


if __name__ == '__main__':
    print("Starting Dashboard...")
    print("Open http://127.0.0.1:8050 in your browser")
    app.run(debug=True)
