"""Render a standalone HTML dashboard with the tested calculation engine embedded."""
from pathlib import Path
from plotly.offline import get_plotlyjs
ROOT=Path(__file__).resolve().parent

def main():
    html=(ROOT/'momentum_dashboard.html').read_text()
    for key,value in {'STYLE':(ROOT/'momentum_dashboard.css').read_text(),'PLOTLY':get_plotlyjs(),'DATA':(ROOT/'outputs/momentum/dashboard_data.json').read_text().replace('<','\\u003c'),'ENGINE':(ROOT/'momentum_engine.js').read_text(),'CLIENT':(ROOT/'momentum_client.js').read_text()}.items():
        html=html.replace('/*'+key+'*/',value)
    (ROOT/'index.html').write_text(html)
    print('Rendered standalone dashboard:',len(html),'characters')
if __name__=='__main__':main()
