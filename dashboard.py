"""Run with python dashboard.py and open the local address it prints."""
from pathlib import Path
import pandas as pd
from dash import Dash, dcc, html, Input, Output
import plotly.express as px

df = pd.read_csv(Path(__file__).parent/'data'/'spacex_launch_dash.csv')
df['Outcome'] = df['class'].map({0:'Other', 1:'Success'})
site = 'Launch Site'
mass = 'Payload Mass (kg)'
version = 'Booster Version Category'
app = Dash(__name__)
app.layout = html.Main([
    html.H2('Falcon 9 landing records'),
    dcc.Dropdown(['All sites',*sorted(df[site].unique())],'All sites',id='site',clearable=False),
    dcc.Graph(id='pie'),
    html.H3('Payload range (kg)'),
    dcc.RangeSlider(0,10000,step=100,value=[0,10000],id='mass',marks={i:str(i) for i in range(0,10001,1000)}),
    dcc.Graph(id='scatter')
],style={'maxWidth':'980px','margin':'auto','fontFamily':'Arial','color':'#133262'})

@app.callback(Output('pie','figure'),Input('site','value'))
def pie(selected):
    all_sites = selected=='All sites'
    d = df[df['class']==1] if all_sites else df[df[site]==selected]
    field = site if all_sites else 'Outcome'
    counts = d.groupby(field).size().reset_index(name='Flights')
    fig = px.pie(counts,names=field,values='Flights',color=field,
        color_discrete_sequence=['#164bb8','#148473','#8c57b6','#cb681a'],
        color_discrete_map={'Success':'#164bb8','Other':'#cb681a'},
        title='Successful landings by site' if all_sites else selected+' landing outcomes')
    fig.update_traces(textinfo='label+value+percent',textposition='outside',sort=False)
    return fig.update_layout(showlegend=False,font_size=18,height=500,margin=dict(t=125,b=50,l=40,r=40))

@app.callback(Output('scatter','figure'),Input('site','value'),Input('mass','value'))
def scatter(selected,bounds):
    d=df[df[mass].between(*bounds)]
    if selected!='All sites':
        d=d[d[site]==selected]
    fig=px.scatter(d,x=mass,y='Outcome',color=version,hover_data=['Flight Number',site],
        labels={version:'Booster'},category_orders={'Outcome':['Other','Success']},
        title=f'{selected}, {bounds[0]:,} to {bounds[1]:,} kg ({len(d)} flights)',
        color_discrete_sequence=['#124fbd','#cd5c00','#078477','#8b46b4','#c22c63'])
    fig.update_traces(marker_size=13,opacity=.75)
    fig.update_xaxes(range=[bounds[0]-200,bounds[1]+200])
    fig.update_yaxes(range=[-.45,1.45],title=None)
    return fig.update_layout(height=350,font_size=16,margin=dict(t=60,b=50,l=90,r=30))
if __name__=='__main__':
    app.run(debug=False)
