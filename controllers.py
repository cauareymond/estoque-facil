from flask import Blueprint, current_app, request, render_template, redirect, url_for, abort
from models import db
import math
bp=Blueprint('estoque',__name__)

def database(): return db(current_app.config['DATABASE'])

@bp.get('/')
def index():
    q=request.args.get('q','').strip()
    with database() as c:
        todos=c.execute('SELECT * FROM produtos ORDER BY nome').fetchall()
    produtos=[p for p in todos if q.casefold() in (p['nome']+' '+p['categoria']).casefold()]
    baixo=sum(p['quantidade']<=p['estoque_minimo'] for p in todos)
    return render_template('index.html',produtos=produtos,total=len(todos),baixo=baixo,q=q)

@bp.route('/novo',methods=['GET','POST'])
@bp.route('/editar/<int:id>',methods=['GET','POST'])
def editar(id=None):
    p={}
    if id is not None:
        with database() as c: p=c.execute('SELECT * FROM produtos WHERE id=?',(id,)).fetchone()
        if p is None: abort(404)
    if request.method=='POST':
        p=request.form.to_dict()
        try:
            nome=p.get('nome','').strip(); categoria=p.get('categoria','').strip(); unidade=p.get('unidade','')
            quantidade=float(p.get('quantidade','')); minimo=float(p.get('estoque_minimo',''))
            if not nome or not categoria or len(nome)>100 or len(categoria)>80 or unidade not in ('kg','L','un','g','ml') or not all(math.isfinite(v) and 0<=v<=1e9 for v in (quantidade,minimo)): raise ValueError()
        except (ValueError,TypeError):
            return render_template('form.html',p=p,id=id,erro='Confira os campos. Informe quantidades válidas e não negativas.'),400
        with database() as c:
            args=(nome,categoria,quantidade,unidade,minimo)
            if id is None: c.execute('INSERT INTO produtos(nome,categoria,quantidade,unidade,estoque_minimo) VALUES(?,?,?,?,?)',args)
            else: c.execute('UPDATE produtos SET nome=?,categoria=?,quantidade=?,unidade=?,estoque_minimo=? WHERE id=?',args+(id,))
        return redirect(url_for('estoque.index'))
    return render_template('form.html',p=dict(p),id=id,erro=None)

@bp.post('/excluir/<int:id>')
def excluir(id):
    with database() as c:
        if not c.execute('DELETE FROM produtos WHERE id=?',(id,)).rowcount: abort(404)
    return redirect(url_for('estoque.index'))
