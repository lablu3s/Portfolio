import graphviz, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import os
O='diagramas/'; BR='#692F17'; CR='#F6EFE8'; AM='#B5651D'; GR='#333333'; LB='#F1E4D6'
FN='Carlito'
def gv(name,dot,title,legend=None,rank='LR'):
    g=graphviz.Digraph(name,format='png');g.attr(rankdir=rank,fontname=FN,dpi='200',pad='0.4',labelloc='t',label=f'<<B>{title}</B>>',fontsize='22',fontcolor=BR,bgcolor='white')
    g.attr('node',fontname=FN,fontsize='13',color=BR,fontcolor=GR,style='filled',fillcolor=CR);g.attr('edge',fontname=FN,fontsize='11',color=BR,fontcolor=GR)
    dot(g)
    if legend: g.attr(label=f'<<B>{title}</B><BR/><FONT POINT-SIZE="12" COLOR="#555555">{legend}</FONT>>')
    g.save(O+name+'.dot');
    for f in ('png','svg'): g.format=f;g.render(O+name,cleanup=False)
    os.remove(O+name) if os.path.exists(O+name) else None
# 1 contexto
def ctx(g):
    g.node('a','Admin\n(proprietário)',shape='box',fillcolor='white');g.node('c','Caixa',shape='box',fillcolor='white');g.node('o','Operador',shape='box',fillcolor='white')
    g.node('s','STOK PRONTU\n(app AppSheet)',shape='circle',fillcolor=BR,fontcolor='white',fontsize='15',width='1.8')
    g.node('gs','Google Sheets\n(dados)',shape='cylinder',fillcolor=LB);g.node('ga','Conta Google\n(autenticação)',shape='component',fillcolor=LB)
    for u in 'aco':g.edge(u,'s',dir='both')
    g.edge('s','gs',dir='both',label='lê / grava registos');g.edge('s','ga',label='identifica o utilizador')
gv('01_contexto',ctx,'Diagrama de contexto','Utilizadores e serviços externos efetivamente utilizados')
# 2 arquitetura
def arq(g):
    with g.subgraph(name='cluster_d') as c:
        c.attr(label='Dispositivo (telemóvel / navegador)',style='rounded',color=BR,fontname=FN,fontcolor=BR)
        c.node('ui','Aplicação STOK PRONTU\n(interface AppSheet)',shape='box');c.node('loc','Armazenamento local\n(modo Offline ready)',shape='cylinder',fillcolor=LB)
    g.node('as','AppSheet\n(regras, expressões, permissões)',shape='box',fillcolor=LB);g.node('au','Autenticação\n(conta Google)',shape='component',fillcolor=LB)
    g.node('gs','Google Sheets\n10 folhas',shape='cylinder',fillcolor=LB)
    g.edge('ui','loc',dir='both',label='registos sem ligação');g.edge('ui','au',label='início de sessão');g.edge('ui','as',dir='both',label='com ligação:\natualização dos registos');g.edge('as','gs',dir='both')
gv('02_arquitetura',arq,'Arquitetura atual','Sem servidores, APIs ou microsserviços próprios. Comportamento exato da sincronização: por confirmar')
# 3 casos de uso
def uc(g):
    g.attr(rankdir='LR');
    for a in ('Admin','Caixa','Operador'):g.node(a,a,shape='box',fillcolor='white')
    with g.subgraph(name='cluster_s') as c:
        c.attr(label='STOK PRONTU',style='rounded',color=BR,fontname=FN,fontcolor=BR)
        for i,u in enumerate(['Iniciar sessão','Consultar catálogo e estante','Identificar stock reduzido','Registar venda','Gerar recibo','Consultar histórico de vendas','Consultar contabilidade diária','Gerir utilizadores e permissões','Vender sem internet']):c.node(f'u{i}',u,shape='ellipse',fillcolor=CR)
    g.node('U','Utilizador autenticado',shape='box',fillcolor='white')
    for a in ('Admin','Caixa','Operador'):g.edge(a,'U',arrowhead='empty')
    g.edge('U','u0')
    for i in range(1,9):g.edge('U',f'u{i}',style='dashed',color='#B5A397',arrowhead='none')
    g.node('leg','Linha contínua: todos os perfis iniciam sessão.\nLinha tracejada: associação exata perfil ↔ caso de uso por confirmar\n(permissões individuais confirmadas pela equipa).',shape='note',fillcolor='#FFF4D6',color=AM,fontsize='11')
gv('03_casos_de_uso',uc,'Diagrama UML de casos de uso','Só funcionalidades confirmadas; matriz por perfil por documentar')
# 4 ERD
def erd(g):
    g.attr('node',shape='plaintext');g.attr(nodesep='0.6',ranksep='0.9')
    def tab(n,cols,color=CR):
        rows=''.join(f'<TR><TD ALIGN="LEFT" PORT="{c[0]}">{c[1]}</TD></TR>' for c in cols)
        g.node(n,f'<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" COLOR="{BR}"><TR><TD BGCOLOR="{BR}"><FONT COLOR="white"><B>{n}</B></FONT></TD></TR>{rows}</TABLE>>')
    tab('Categorias',[('n','<B>PK</B> Nome_Categoria')])
    tab('Produto',[('id','<B>PK</B> ID_Produto'),('cat','FK Categoria'),('p','Nome_Produto · Preco · Foto · Descricao')])
    tab('Estante',[('id','<B>PK</B> ID_Estante'),('np','FK Nome_Produto'),('s','Stock_Inicial · Ultimo_Registo'),('v','<I>virtuais: Categoria, Preco_Unitario, Imagem, Quantidade_Stock</I>')])
    tab('Vendas',[('id','<B>PK</B> ID_Venda'),('c','Data_Hora · Caixa · Estado'),('v','Valor_Entregue · Valor_Total'),('x','<I>virtuais: Total, Troco, IVA_Total</I>')])
    tab('Itens_Venda',[('id','<B>PK</B> ID_Item'),('v','FK Venda'),('p','FK Produto (→ Estante)'),('q','Quantidade · IVA · Subtotal'),('x','<I>virtual: Preco_Unitario</I>')])
    tab('Utilizador',[('e','<B>PK</B> Email'),('n','Nome · Perfil'),('x','<I>virtual: Ultimo_Acesso</I>')])
    tab('Contabilidade_Diaria',[('id','<B>PK</B> ID_Fecho'),('d','Data · Total_Vendas_Dia'),('t','Total_Itens_Vendidos · Total_Transacoes · Observacoes')])
    tab('Solicitacao',[('id','<B>PK</B> ID_Solicitacao'),('u','Utilizador · Nome · Codigo · Status · Data_Solicitacao')])
    g.edge('Produto:cat','Categorias:n',label='N:1');g.edge('Estante:np','Produto:id',label='N:1');g.edge('Itens_Venda:v','Vendas:id',label='N:1');g.edge('Itens_Venda:p','Estante:id',label='N:1')
    g.edge('Vendas:c','Utilizador:n',style='dashed',label='inferida\n(Caixa = Nome)');g.edge('Contabilidade_Diaria:d','Vendas:c',style='dashed',label='inferida\n(por data)')
gv('04_ERD',erd,'Modelo de dados (ERD)','Tabelas e campos reais do Excel. Contínuo: relação com referência; tracejado: relação inferida das expressões',rank='TB')
# 8 atividade venda / 10 contab / 9 estados / 11 navegação / 12 permissões
def atv(g):
    g.node('s','Início',shape='circle',fillcolor=BR,fontcolor='white',width='0.5');
    st=[('a','Iniciar sessão\n(caixa identificado)'),('b','Abrir Nova venda'),('c','Adicionar produtos e quantidades')]
    for k,t in st:g.node(k,t,shape='box',style='rounded,filled')
    g.node('d','Produto com\nstock disponível?',shape='diamond',fillcolor='#FFF4D6');g.node('e','Calcular subtotais, IVA e total',shape='box',style='rounded,filled')
    g.node('f','Registar valor entregue',shape='box',style='rounded,filled');g.node('g','Valor entregue ≥ total?',shape='diamond',fillcolor='#FFF4D6')
    g.node('h','Calcular troco\nSalvar venda',shape='box',style='rounded,filled');g.node('i','Stock da estante\nreduz automaticamente',shape='box',style='rounded,filled');g.node('j','Gerar recibo',shape='box',style='rounded,filled');g.node('x','Fim',shape='doublecircle',fillcolor=BR,fontcolor='white',width='0.5')
    g.node('w','Rever quantidade\n(regra de stock: por confirmar)',shape='box',style='dashed,filled',fillcolor='white')
    for a,b in [('s','a'),('a','b'),('b','c'),('c','d')]:g.edge(a,b)
    g.edge('d','e',label='sim');g.edge('d','w',label='não');g.edge('w','c',style='dashed');g.edge('e','f');g.edge('f','g');g.edge('g','h',label='sim');g.edge('g','f',label='não, corrigir');g.edge('h','i');g.edge('i','j');g.edge('j','x')
gv('08_atividades_venda',atv,'Diagrama de atividades — Processo de venda','Ordem adaptada ao formulário real Nova venda; validação de stock insuficiente: por confirmar',rank='TB')
def est(g):
    g.node('s','',shape='circle',fillcolor=BR,width='0.25');g.node('A','Aberto',shape='box',style='rounded,filled');g.node('F','Finalizada',shape='box',style='rounded,filled');g.node('x','',shape='doublecircle',fillcolor=BR,width='0.25')
    g.edge('s','A',label='criar venda');g.edge('A','F',label='confirmar venda');g.edge('F','x')
    g.node('n','Estados reais nos dados: Aberto, Finalizada.\nNota: vendas Aberto já contam no cálculo do stock.\nSem estado Cancelada/Anulada (proposta futura).',shape='note',fillcolor='#FFF4D6',color=AM,fontsize='11');g.edge('A','n',style='dotted',arrowhead='none')
gv('09_estados_venda',est,'Diagrama de estados — Venda')
def ct(g):
    for k,t in [('a','Vendas do dia registadas'),('b','Agrupar por data'),('c','Somar valor total das vendas'),('d','Somar itens vendidos'),('e','Contar transações'),('f','Registar fecho (ID FCH-nnn)'),('h','Consultar na vista Contabilidade')]:g.node(k,t,shape='box',style='rounded,filled')
    g.node('s','',shape='circle',fillcolor=BR,width='0.25');g.node('x','',shape='doublecircle',fillcolor=BR,width='0.25')
    g.edge('s','a');g.edge('a','b')
    for k in 'cde':g.edge('b',k)
    for k in 'cde':g.edge(k,'f')
    g.edge('f','h');g.edge('h','x')
    g.node('n','Observação: pode existir mais de um fecho no mesmo dia\n(FCH-003 e FCH-004, 26/11/2026) — regra por definir.',shape='note',fillcolor='#FFF4D6',color=AM,fontsize='11');g.edge('f','n',style='dotted',arrowhead='none')
gv('10_atividades_contabilidade',ct,'Diagrama de atividades — Contabilidade diária',rank='TB')
def nav(g):
    g.node('m','Menu lateral',shape='box',fillcolor=BR,fontcolor='white')
    for k,t in [('u','Utilizadores'),('c','Catálogo'),('k','Contabilidade'),('s','Sobre'),('f','Feedback')]:g.node(k,t,shape='box',style='rounded,filled');g.edge('m',k)
    with g.subgraph(name='cluster_b') as c:
        c.attr(label='Barra inferior',style='rounded',color=BR,fontname=FN,fontcolor=BR)
        for k,t in [('e','Estante'),('n','Nova venda'),('d','Detalhes das vendas')]:c.node(k,t,shape='box',style='rounded,filled',fillcolor='white')
    g.edge('m','e',style='dashed');g.node('np','Novo produto\n(formulário)',shape='box',style='rounded,filled',fillcolor='white');g.edge('e','np',label='botão +');g.edge('u','nu',style='invis') if False else None
    g.node('ni','Itens da venda',shape='box',style='rounded,filled',fillcolor='white');g.edge('n','ni',label='Novo')
gv('11_mapa_navegacao',nav,'Mapa de navegação','Interfaces reais da app (capturas de 02/12/2026). Menu também mostra App Gallery e Add Shortcut (AppSheet)')
def perm(g):
    g.attr('node',shape='plaintext')
    ops=['Consultar catálogo/estante','Registar venda','Consultar contabilidade','Gerir produtos','Gerir utilizadores','Alterar permissões']
    prof=['Admin','Caixa','Operador']
    rows=''.join(f'<TR><TD ALIGN="LEFT" BGCOLOR="{CR}">{o}</TD>'+''.join('<TD BGCOLOR="#FFF4D6">por confirmar</TD>' for _ in prof)+'</TR>' for o in ops)
    head='<TR><TD BGCOLOR="%s"><FONT COLOR="white"><B>Operação</B></FONT></TD>'%BR+''.join(f'<TD BGCOLOR="{BR}"><FONT COLOR="white"><B>{p}</B></FONT></TD>' for p in prof)+'</TR>'
    g.node('t',f'<<TABLE BORDER="1" CELLBORDER="1" CELLSPACING="0" COLOR="{BR}" CELLPADDING="8">{head}{rows}</TABLE>>')
    g.node('n','Confirmado pela equipa: perfis Admin, Caixa e Operador; permissões individuais; acesso só de leitura; acesso só para vendas.\nA atribuição exata por perfil e operação ainda precisa de documentação (exportar regras de segurança do AppSheet).',shape='note',fillcolor='#FFF4D6',color=AM,fontsize='11');g.edge('t','n',style='invis')
gv('12_matriz_permissoes',perm,'Matriz visual de permissões','Sem permissões atribuídas sem evidência',rank='TB')
# futuros
def fpe(g):
    for k,t in [('a','Consumo médio diário'),('b','Prazo de entrega (dias)'),('c','Stock de segurança'),('d','Ponto de encomenda =\nconsumo × prazo + segurança'),('e','Stock atual ≤ ponto de encomenda?'),('f','Sugerir encomenda'),('g','Definir quantidade a encomendar\n(decisão distinta do momento)')]:g.node(k,t,shape='diamond' if k=='e' else 'box',style='rounded,filled' if k!='e' else 'filled',fillcolor=CR if k!='e' else '#FFF4D6')
    g.edge('a','d');g.edge('b','d');g.edge('c','d');g.edge('d','e');g.edge('e','f',label='sim');g.edge('f','g')
    g.node('x','Exemplo: 4 un./dia × 3 dias + 6 = 18 unidades',shape='note',fillcolor='#FFF4D6',color=AM,fontsize='11');g.edge('d','x',style='dotted',arrowhead='none')
gv('13_futuro_ponto_de_encomenda',fpe,'Proposta futura — Ponto de encomenda','PROPOSTA FUTURA: não implementado',rank='TB')
def frc(g):
    for k,t in [('a','Identificar a encomenda\n(ex.: 50 unidades)'),('b','Registar quantidade recebida\n(ex.: 40)'),('c','Comparar encomendado × recebido'),('e','Atualizar stock com as 40 unidades aceites'),('f','Registar 10 pendentes'),('h','Acompanhar quantidades pendentes')]:g.node(k,t,shape='box',style='rounded,filled')
    g.node('d','Recebeu tudo?',shape='diamond',fillcolor='#FFF4D6');g.node('z','Encomenda concluída',shape='box',style='rounded,filled',fillcolor='white')
    g.edge('a','b');g.edge('b','c');g.edge('c','d');g.edge('d','z',label='sim');g.edge('d','e',label='não');g.edge('e','f');g.edge('f','h')
gv('14_futuro_rececao_parcial',frc,'Proposta futura — Receção parcial de mercadorias','PROPOSTA FUTURA: não implementado',rank='TB')
# ---- sequence diagrams (matplotlib)
def seq(name,title,parts,msgs,sub=''):
    n=len(parts);W=2.6*n;H=1.2+0.62*len(msgs)+0.9
    fig,ax=plt.subplots(figsize=(W,H));ax.set_xlim(0,n);ax.set_ylim(0,H);ax.axis('off')
    xs=[i+0.5 for i in range(n)];top=H-1.1
    fig.text(0.02,0.975,title,fontsize=17,color=BR,fontweight='bold',va='top',family=FN)
    if sub:fig.text(0.02,0.935,sub,fontsize=10.5,color='#555555',va='top',family=FN)
    for x,p in zip(xs,parts):
        ax.add_patch(FancyBboxPatch((x-0.42,top),0.84,0.5,boxstyle='round,pad=0.02',fc=BR,ec=BR));ax.text(x,top+0.25,p,color='white',ha='center',va='center',fontsize=10.5,fontweight='bold',family=FN)
        ax.plot([x,x],[0.3,top],color='#B5A397',lw=1,ls='--',zorder=0)
    y=top-0.45
    for m in msgs:
        if m[0]=='note':
            ax.add_patch(FancyBboxPatch((xs[m[1]]-0.4,y-0.2),xs[m[2]]-xs[m[1]]+0.8,0.4,boxstyle='round,pad=0.02',fc='#FFF4D6',ec=AM));ax.text((xs[m[1]]+xs[m[2]])/2,y,m[3],ha='center',va='center',fontsize=9.5,family=FN,color=GR)
        else:
            a,b,t,dash=m;xa,xb=xs[a],xs[b]
            if a==b:
                ax.annotate('',xy=(xa+0.02,y-0.12),xytext=(xa+0.02,y+0.12),arrowprops=dict(arrowstyle='->',color=BR,lw=1.3,connectionstyle='arc3,rad=-1.2'));ax.text(xa+0.15,y,t,fontsize=9.5,va='center',family=FN,color=GR)
            else:
                ax.annotate('',xy=(xb,y),xytext=(xa,y),arrowprops=dict(arrowstyle='->',color=BR,lw=1.3,ls='--' if dash else '-'));ax.text((xa+xb)/2,y+0.1,t,fontsize=9.5,ha='center',va='bottom',family=FN,color=GR)
        y-=0.62
    for f,dpi in (('png',200),('svg',None)):fig.savefig(O+name+'.'+f,dpi=dpi,bbox_inches='tight',facecolor='white')
    plt.close(fig)
seq('05_secuencia_autenticacao','Diagrama de sequência — Autenticação',['Utilizador','App','Conta Google','AppSheet'],[
 (0,1,'Abrir a aplicação',False),(1,2,'Pedir identificação',False),(2,1,'Conta autenticada (email)',True),(1,3,'Verificar email na tabela Utilizador',False),(3,1,'Nome e perfil',True),('note',1,3,'Permissões exatas por perfil: por documentar'),(1,0,'Acesso às vistas autorizadas',True)],
 'Caixa = LOOKUP(USEREMAIL(), "Utilizador", "Email", "Nome")')
seq('06_secuencia_venda','Diagrama de sequência — Realização de uma venda',['Caixa','App (Nova venda)','Estante / Produto','Vendas / Itens','Recibo'],[
 (0,1,'Abrir Nova venda',False),(1,1,'Caixa preenchido (utilizador autenticado)',False),(0,1,'Novo: escolher produto e quantidade',False),(1,2,'Ler preço e stock',False),(1,3,'Subtotal = Qtd × Preço; IVA (15% incluído)',False),(1,1,'Total da venda',False),(0,1,'Registar valor entregue',False),(1,1,'Troco = entregue − total',False),(0,1,'Salvar (Estado: Aberto → Finalizada)',False),(1,3,'Gravar venda e itens',False),(3,2,'Stock = inicial − quantidades vendidas',True),(1,4,'Gerar recibo PDF',False)],
 'Ordem adaptada ao formulário real; momento exato da passagem a Finalizada: por confirmar')
seq('07_secuencia_venda_offline','Diagrama de sequência — Venda sem internet',['Caixa','App no dispositivo','Armazenamento local','AppSheet / Google Sheets'],[
 ('note',0,3,'Sem ligação à internet'),(0,1,'Registar venda (Nova venda)',False),(1,2,'Guardar registo no dispositivo',False),(2,1,'Registo guardado',True),(1,0,'Venda visível no dispositivo',True),('note',0,3,'A ligação regressa'),(1,3,'Enviar alterações pendentes',False),(3,1,'Dados atualizados',True),('note',0,3,'Por confirmar: recibo offline, conflitos, vários dispositivos')],
 'Vendas offline confirmadas pela equipa; o comportamento após reconexão ainda precisa de teste registado')
print(sorted(os.listdir(O)))
