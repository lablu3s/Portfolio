## 📦 Módulo 9 — Demo Day

### Seja bem-vindo ao repositório do Demo Day. Este é o módulo final do percurso educativo no âmbito do Programa SKODJI DIGITAL.

## 👥 Equipa Stok Prontu

* **Lorette Araújo** (Coordenadora) — *Desenvolvimento da base de dados, configuração do AppSheet e gestão de projeto*
* **Aida Rodrigues** (Membro) — *Documentação técnica e identidade visual do projeto*


Este repositório documenta a elaboração do Projeto Final para demonstração e avaliação no **Demo Day**. Contém a documentação técnica, o relatório de dados, a apresentação (pitch) e um vídeo demonstrativo.

# 📦🛒 Stok Prontu
> App de Gestão diária de inventário e vendas para o comércio local

O **Stok Prontu** é uma solução desenvolvida para simplificar a gestão operacional de pequenos e médios estabelecimentos comerciais. A aplicação centraliza o controlo de stock em tempo real com **sincronização offline suportada pelo AppSheet**, o registo ágil de vendas no balcão, o cálculo automático de valores e a emissão instantânea de recibos em PDF.

Desenvolvida na plataforma no-code **Google AppSheet** utilizando o **Google Sheets** como base de dados, a solução foi concebida para garantir a continuidade operacional de lojas sem dependência de ligação contínua à internet.

---

## 🚀 O Problema e a Solução

### ⚠️ O Problema
Muitos pequenos comerciantes em Cabo Verde enfrentam desafios diários no controlo do seu negócio, tais como:
- **Rotura de stock inesperada:** Dificuldade em acompanhar as saídas e saber exatamente quais artigos precisam de reposição.
- **Erros no cálculo de trocos e totais:** Falhas manuais durante o atendimento em momentos de maior afluência.
- **Falta de comprovativos profissionais:** Ausência de um sistema simples e rápido para emitir recibos claros e personalizados aos clientes.
- **Custos elevados de software tradicional:** Soluções de POS/ERP complexas que exigem infraestrutura dispendiosa e ligação constante à internet.

### 💡 A Solução Proposta
O **Stok Prontu** resolve estes problemas ao oferecer uma aplicação móvel e desktop intuitiva, de baixo custo e com suporte a funcionamento *offline*, permitindo:
1. **Validação Ativa de Inventário:** Impedir vendas acima da quantidade real em stock.
2. **Cálculo Automático de Vendas:** Atualização instantânea dos subtotais, total da compra e valor a devolver ao cliente.
3. **Emissão de Recibos em PDF:** Geração automática e envio de recibos com design profissional e harmonizado com a identidade visual da marca.
4. **Organização na Nuvem:** Gravação direta de todos os documentos gerados numa estrutura organizada no Google Drive.

---

## ✨ Principais Funcionalidades

* **📡 Sincronização Offline Automática:** Funcionamento contínuo sem rede e sincronização em segundo plano assim que o dispositivo volta a ter ligação.
* **📦 Gestão Dinâmica de Stock:** Base de dados otimizada para navegação fluida por dezenas de itens. Colunas virtuais calculam o stock atualizado automaticamente com base nas entradas e saídas de mercadoria.
* **⚡ Ações Rápidas:** Botões diretos nas diferentes vistas para atualizar quantidades de produtos na estante, adicionar ou eliminar produtos, finalizar vendas e efectuar o fecho da contabilidade diária sem abrir formulários extensos.
* **🚨 Alertas Visuais de Stock Crítico:** *Format Rules* personalizadas que destacam automaticamente a amarelo os produtos com quantidade abaixo do limite mínimo.
* **🚨 Automação de Stock Crítico:** Disparo de *Bot* de automação quando os produtos atingem uma quantidade abaixo do limite mínimo, enviando uma notificação por email.
* **📋 Seleção Dinâmica de Categorias:** Padronização de categorias via listas *drop-down*.
* **🛡️ Proteção contra Vendas Sem Stock:** Alertas e bloqueios automáticos caso a quantidade inserida supere o inventário disponível.
* **💳 Registo Rápido de Vendas:** Seleção de produtos com cálculo automático de subtotal por item.
* **💵 Gestão de Pagamentos:** Registo do valor entregue pelo cliente com cálculo automático de troco e validações para evitar valores negativos.
* **📄 Automação de Recibos em PDF:** Disparo de *Bot* de automação ao finalizar cada venda, gerando um documento estilizado com a marca **Stok Prontu**.
* **📱 Multiplataforma (Android, iOS e Web):** Aplicação instalável via AppSheet em smartphones, tablets e navegadores.

---

## 🛠️ Stack Tecnológica & Ferramentas

| Componente | Tecnologia | Descrição |
| --- | --- | --- |
| **Base de Dados (Backend/Data Layer)** | **Google Sheets** | Alojamento relacional dos dados (`Utilizador`, `Produto`, `Categorias`, `Estante`, `Itens_Venda`, `Vendas` e `Contabilidade_Diaria`). |
| **Plataforma de Desenvolvimento (Frontend/App)** | **Google AppSheet** | Motor no-code responsável pela interface, regras de negócio e motor offline. |
| **Elaboração de Documentação** | **Google Docs / ferramentas de IA** | Criação e organização da documentação técnica. |
| **Armazenamento de Ficheiros** | **Google Drive** | Alojamento dos dados, imagens e templates utilizados no AppSheet. |
| **Design & Identidade** | **Canva / Gemini** | Criação de logótipo personalizado, paleta de cores (#66331E) e prototipagem visual. |
| **Produção Audiovisual** | **Canva / CapCut** | Criação do vídeo demonstrativo do funcionamento da aplicação. |

---

## 📐 Arquitetura de Dados (Google Sheets)

A base de dados no Google Sheets é estruturada nas seguintes tabelas principais:

### Tabela `Utilizador`

Esta tabela contém os dados dos utilizadores da aplicação e define a respetiva função no sistema.

* `Email` (Key): identifica o utilizador no sistema.
* `Nome` (Name): indica o nome completo do utilizador.
* `Perfil` (Enum - 'Admin', 'Caixa', 'Operador'): define o tipo de utilizador e as respetivas responsabilidades.

Os perfis previstos são:

* **Admin:** administração da aplicação, utilizadores e configurações gerais.
* **Caixa:** realização e acompanhamento das operações de venda.
* **Operador:** apoio à gestão de produtos e atualizações de stock.

### Tabela: `Produto`

Esta tabela reúne o catálogo principal dos artigos vendidos, incluindo os seus dados comerciais e visuais.

* `ID_Produto` (Key): identifica de forma única cada produto do catálogo.
* `Nome_Produto` (Text): apresenta o nome comercial do produto.
* `Categoria` (Ref): associa o produto à categoria correspondente.
* `Preco` (Price): indica o preço de venda unitário do produto.
* `Foto` (Image): guarda a imagem utilizada para representar visualmente o produto.
* `Descricao` (LongText): fornece informações adicionais sobre o produto.

### Tabela: `Categorias`

Esta tabela contém a lista das categorias dos produtos.

* `Nome_Categoria` (Text): identifica o nome da categoria utilizada para organizar os produtos.


### Tabela: `Estante`

Esta tabela controla o stock disponível de cada produto e mantém o registo das quantidades e atualizações.

* `ID_Estante` (Key): identifica de forma única cada registo de stock da estante.
* `Nome_Produto` (Text): indica o produto associado ao registo de stock.
* `Categoria` (Ref): associa o produto em stock à respetiva categoria.
* `Stock_Inicial` (Number): representa a quantidade inicial registada para o produto.
* `Quantidade_Stock` (Number): apresenta a quantidade atualmente disponível na estante.
* `Preco_Unitario` (Price): indica o preço unitário utilizado no controlo de stock.
* `Ultimo_Registo` (DateTime): guarda a data e hora da última atualização do stock.

### Tabela: `Itens_Venda`

Esta tabela relaciona cada venda aos produtos comprados e guarda a quantidade e o valor de cada item.

* `ID_Item` (Key): identifica de forma única cada linha de produto numa venda.
* `Venda` (Ref): associa o item à venda à qual pertence.
* `Produto` (Ref): identifica o produto incluído na venda.
* `Quantidade` (Number): indica quantas unidades do produto foram vendidas.
* `IVA` (Price): apresenta o valor do IVA aplicado ao item.
* `Subtotal` (Price): calcula o valor total do item com base na quantidade e no preço.

### Tabela: `Vendas`

Esta tabela regista as transações realizadas, incluindo a data, o estado do pagamento e os respetivos valores.

* `ID_Venda` (Key): identifica de forma única cada venda registada.
* `Data_hora` (DateTime): guarda a data e hora em que a venda foi criada ou registada.
* `Caixa` (Ref): associa a venda ao utilizador responsável pela operação.
* `Estado` (Enum - 'Aberta', 'Finalizada'): indica se a venda está em curso ou já foi concluída.
* `Valor_Entregue` (Price): registra o montante entregue pelo cliente no pagamento.
* `Valor_Total` (Price): apresenta o valor total calculado para a venda.

### Tabela: `Contabilidade_Diaria`

Esta tabela apresenta o resumo diário das vendas e permite acompanhar o desempenho e o volume de operações da loja.

* `ID_Fecho` (Key): identifica de forma única cada fecho diário da contabilidade.
* `Data` (DateTime): indica o dia correspondente ao resumo contabilístico.
* `Total_Vendas_Dia` (Price): apresenta o montante total das vendas realizadas no dia.
* `Total_Itens_Vendidos` (Number): indica o número total de itens vendidos no dia.
* `Total_Transacoes` (Number): apresenta a quantidade de vendas realizadas no dia.
* `Observacoes` (LongText): permite guardar notas adicionais sobre o fecho ou ocorrências do dia.

### Relações principais

- `Categorias` (1) relaciona-se com vários registos de `Produto` e `Estante` através dos campos `Categoria`.
- `Utilizador` (1) pode estar associado a várias vendas através do campo `Vendas.Caixa`, identificando o utilizador responsável pela operação.
- `Produto` (1) pode estar associado a vários registos de `Estante`, permitindo a gestão individual do seu stock.
- `Vendas` (1) contém vários registos de `Itens_Venda` através de `Itens_Venda.Venda`.
- `Estante` (1) pode aparecer em vários registos de `Itens_Venda` através de `Itens_Venda.Produto`, associando cada linha vendida ao produto em stock.
- `Contabilidade_Diaria` consolida os dados de `Vendas` e `Itens_Venda` por data, apresentando os totais das vendas, itens vendidos e transações.

Os 50 artigos iniciais de teste foram baseados no contexto de uma pequena loja de produtos essenciais em Cabo Verde.

## 📱 Estrutura da Interface (UI/UX)

A aplicação foi organizada em 3 vistas centrais no menu inferior para maximizar a produtividade:

1. **📦 Estante (Deck View):** Vista principal com pesquisa, agrupamento por categoria, indicadores visuais de stock baixo e botões de ação rápida.
2. **💳 Nova Venda (Form View):** Formulário para registar uma nova venda, com seleção de produtos e quantidades.
3. **🛒 Detalhes das Vendas (Table View):** Vista organizada em formato de tabela com todas as informações referentes às vendas.

No menu lateral foram organizadas as vistas secundárias:

1. **👤 Utilizadores (Table View):** Vista organizada por utilizador, com o email, nome e perfil de acesso (Admin, Caixa ou Operador).
2. **📦 Catálogo (Gallery View):** Vista de galeria para consultar visualmente os produtos do inventário e suas descrições.
3. **💵 Contabilidade (Table View):** Vista organizada por data, referente ao fecho da contabilidade diária.

## 👥 Equipa de Desenvolvimento

O projeto foi concebido e executado por uma equipa dedicada de 2 elementos:

| Membro | Função | Foco Técnico |
| :--- | :--- | :--- |
| **Lorette Araújo** | **Desenvolvedora de App e Dados** | • Modelação da base de dados no Google Sheets.<br>• Configuração de tabelas, relações e colunas virtuais no AppSheet.<br>• Implementação de fórmulas de validação, somatórios e cálculos.<br>• Configuração dos *Bots* de automação para geração de PDF.<br>• Produção do vídeo demonstrativo da aplicação. |
| **Aida Rodrigues** | **Designer e Documentadora Técnica** | • Criação da identidade visual completa e logótipo da marca **Stok Prontu**.<br>• Concepção e estilização do modelo de recibo no Google Docs.<br>• Elaboração de especificações técnicas, manuais e documentação do projeto. |

## 🛠️ Estágio de Implementação

### ✅ Já implementado

- [x] Base de dados estruturada no Google Sheets.
- [x] Estrutura de utilizadores com email, nome e perfis Admin, Caixa e Operador.
- [x] Gestão de produtos, categorias e quantidade em stock.
- [x] Atualização automática do stock com base nas entradas e vendas.
- [x] Alertas visuais e automáticos para produtos com stock crítico.
- [x] Interface organizada nas vistas de Estante, Nova Venda e Vendas.
- [x] Registo de vendas, cálculo de subtotais, totais e trocos.
- [x] Validação para impedir vendas superiores ao stock disponível.
- [x] Geração automática de recibos profissionais em PDF.
- [x] Organização dos documentos e dados no Google Drive.
- [x] Sincronização offline e acesso multiplataforma através do AppSheet.
- [x] Visualização da contabilidade diária.
- [x] Documentação técnica, identidade visual e vídeo demonstrativo.

### 🔄 Por implementar ou concluir

- [ ] Implementar um ecrã de login para autenticação dos utilizadores.
- [ ] Desenvolver um módulo de gestão de reposição de produtos, incluindo pedidos e registo de novas entradas.
- [ ] Realizar testes piloto com utilizadores em contexto comercial real.
- [ ] Recolher feedback dos utilizadores sobre a usabilidade e o desempenho da aplicação.
- [ ] Ajustar validações, formatos e mensagens com base nos resultados dos testes.
- [ ] Expandir o conjunto de testes com mais categorias e cenários de vendas.
- [ ] Criar rotinas de backup e recuperação da base de dados no Google Sheets.
- [ ] Publicar a aplicação para um conjunto limitado de utilizadores finais.
- [ ] Definir responsabilidades, periodicidade de manutenção e procedimentos de suporte.

> Nesta fase, a solução já demonstra os resultados essenciais esperados — controlo de stock, registo de vendas, cálculo automático de valores e emissão de recibos — e encontra-se preparada para validação prática. Os próximos planos consistem em implementar o ecrã de login e o módulo de reposição de produtos, testar a aplicação com utilizadores reais, recolher feedback, corrigir eventuais falhas e evoluir a plataforma para uma utilização mais ampla e sustentável.

## 📁 Estrutura do Repositório

```text
M9_Stok_Prontu_Demo_Day/           # Projeto de gestão de stock STOK PRONTU
├── docs/                          # Documentação e materiais do projeto
│   ├── 01_MVP/                    # Definição, validação e planeamento do MVP
│   │   ├── Definicao_e_Validacao_do_MVP.pdf # Âmbito e validação do produto mínimo viável
│   │   └── Roadmap_do_Produto.pdf # Etapas previstas para evolução do produto
│   ├── 02_Documentacao_Tecnica/   # Especificações e modelos técnicos
│   │   ├── Diagramas_UML/         # Diagramas UML e script de geração
│   │   ├── Casos_de_Uso.pdf       # Atores e casos de uso da aplicação
│   │   ├── Desenho_e_Arquitetura_do_Sistema.pdf # Componentes e arquitetura da solução
│   │   ├── Dicionario_de_Dados.xlsx # Campos, tipos e descrições dos dados
│   │   ├── Engenharia_de_Requisitos_EARS.pdf # Requisitos descritos no formato EARS
│   │   ├── Matriz_de_Permissoes.xlsx # Permissões por perfil de utilizador
│   │   ├── Matriz_de_Rastreabilidade.xlsx # Relação entre requisitos e validações
│   │   ├── Stok_Prontu_Base_de_Dados_Produtos.pdf # Documentação do catálogo de produtos
│   │   ├── Stok_Prontu_Base_de_Dados_Produtos.xlsx # Dados editáveis dos produtos
│   │   └── Stok_Prontu_Especificacao_Tecnica.pdf # Fórmulas, tabelas e regras técnicas
│   ├── 03_Testes_e_Utilizacao/    # Materiais de testes e apoio aos utilizadores
│   │   ├── Evidencias/            # Capturas de ecrã e exemplo de recibo
│   │   ├── Guia_Rapido_Caixa.pdf  # Instruções rápidas para operações de caixa
│   │   ├── Manual_do_Utilizador.pdf # Instruções de utilização da aplicação
│   │   ├── Plano_de_Testes.xlsx   # Casos e resultados esperados dos testes
│   │   └── Relatorio_de_Validacao.pdf # Resultados da validação da solução
│   ├── 04_Modelo de Negocio/      # Planeamento comercial e financeiro
│   │   ├── Business_Model_Canvas.pdf # Modelo de negócio numa página
│   │   ├── Modelo_Financeiro_CVE.xlsx # Previsões financeiras em escudos cabo-verdianos
│   │   ├── Proposta_de_Negocio.pdf # Proposta de valor e implementação do negócio
│   │   ├── Questionario_Validacao_Mercado.pdf # Questionário de validação do mercado
│   │   └── Value_Proposition_Canvas.pdf # Necessidades dos clientes e valor da solução
│   └── 05_Comunicacao_e_Demo_Day/ # Materiais de comunicação e apresentação
│       ├── Apresentacao_STOK_PRONTU_Demo_Day.pdf # Apresentação do projeto no Demo Day
│       ├── Identidade_Visual.pdf  # Elementos da identidade visual da marca
│       └── Pitch_5_Minutos.pdf    # Guião para apresentação de cinco minutos
├── media/                         # Imagens e vídeos da aplicação
│   ├── Imagens de Produtos/       # Imagens dos produtos do catálogo
│   ├── demonstração_app.mp4       # Demonstração geral da aplicação
│   ├── Launch_image.jfif          # Imagem de abertura da aplicação
│   ├── Logo.png                   # Logótipo da STOK PRONTU
│   ├── Stok Prontu_mobile.mp4     # Demonstração da aplicação em dispositivo móvel
│   └── Stok Prontu_web.mp4        # Demonstração da aplicação no navegador
├── templates/                     # Modelos e exemplos de documentos gerados
│   ├── Recibo_VND-001_2026-11-25_Exemplo.pdf # Exemplo de recibo emitido
│   └── Template_recibo.pdf        # Modelo de recibo usado pela aplicação
├── LICENSE                       # Termos da licença MIT do projeto
└── README.md                     # Documentação principal do projeto
```

---

## ⚙️ Como Configurar e Implementar o Projeto

### 🔗 Acesso à Aplicação (Restrito)

> [Install on mobile](https://www.appsheet.com/newshortcut/c4ee3679-5821-4135-8ffb-03ef317132a5)

> [Open in browser](https://www.appsheet.com/start/c4ee3679-5821-4135-8ffb-03ef317132a5)


### 1. Preparar o Google Sheets
1. Crie uma nova folha de cálculo no Google Drive com as abas `Utilizador`, `Produto`, `Estante`, `Categorias`, `Itens_Venda`, `Vendas` e `Contabilidade_Diaria`.
2. Preencha os cabeçalhos das colunas conforme descrito na secção **Arquitetura de Dados**.
3. Adicione os 50 artigos iniciais de teste.

### 2. Gerar a App no AppSheet
1. No menu do Google Sheets, aceda a **Extensões > AppSheet > Criar uma app**.
2. Aguarde a importação automática das tabelas.

### 3. Configurar e personalizar a App
1. Configure os dados das tabelas e as respetivas propriedades.
2. Organize as vistas e os menus e defina a forma como os dados serão apresentados.
3. Formate os elementos visuais, incluindo o logótipo, as cores, os tamanhos e a tipografia.
4. Configure os botões de ação para as operações pretendidas.
5. Configure os Bots de automação para executar as atividades da aplicação.
6. Configure a segurança e o início de sessão.

### 4. Ativar a Sincronização Offline
1. No painel do AppSheet, vá a **Security / App Properties > Offline Sync**.
2. Ative as opções:
   * `Store offline content for offline use`
   * `The app can start when offline`
   * `Automatic sync`
3. Guarde as alterações (**Save**).

### 5. Testar o Modo Offline no Telemóvel
1. Instale a app **AppSheet** na Play Store / App Store.
2. Inicie sessão com a sua conta Google e abra a app do inventário.
3. Ative o **Modo de Avião** no dispositivo.
4. Faça edições no stock ou adicione novos produtos.
5. Desative o Modo de Avião e confirme a atualização automática dos dados na folha do Google Sheets.

---

### 🤖 Declaração de Uso de Inteligência Artificial
Durante o desenvolvimento deste projeto, foram utilizadas ferramentas de inteligência artificial como apoio à elaboração e revisão da documentação, à organização de ideias, à estruturação técnica e à criação de elementos visuais. Especificamente, a equipa utilizou o **Canva** no design e na identidade visual, o **Gemini** na pesquisa e geração de conteúdo, o **Manus** na organização e produção documental e o **Claude** na revisão e estruturação técnica. Todas as decisões técnicas, funcionalidades da aplicação e informações apresentadas foram orientadas e validadas pela equipa do projeto. Os documentos e ficheiros produzidos com apoio de IA foram sujeitos a revisão humana antes da sua utilização.

---

### 📝 Uso e Reutilização
Este projeto foi desenvolvido para fins demonstrativos e académicos de gestão comercial. Sinta-se à vontade para adaptar e reutilizar a estrutura no seu próprio negócio.

---
### 📝 Licença e direitos de propriedade intelectual
© 2026 Aida Rodrigues e Lorette Araújo — STOK PRONTU.

Os materiais técnicos originais do projeto são disponibilizados sob a licença MIT, nos termos e dentro do âmbito definidos no ficheiro LICENSE.

As imagens de produtos e as marcas comerciais apresentadas na aplicação são utilizadas para fins ilustrativos e de demonstração do protótipo, no contexto do programa Skodji Digital Reskilling.

Os direitos sobre essas imagens e marcas pertencem aos respetivos titulares. A sua utilização não implica qualquer parceria, patrocínio ou associação comercial com a STOK PRONTU.

O logótipo, a identidade visual e a marca STOK PRONTU, assim como os conteúdos de terceiros e as tecnologias proprietárias utilizadas no desenvolvimento da aplicação, não estão abrangidos pela licença MIT do projeto.

Uma futura exploração comercial da aplicação deverá considerar os direitos e as autorizações aplicáveis à utilização destes recursos.
