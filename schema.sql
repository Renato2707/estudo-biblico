-- Banco de estudo bíblico de Renato Lira — curso "A Bíblia Comentada com Rodrigo Silva"
-- Esquema (SQLite). Referências de capítulo/versículo seguem a numeração protestante;
-- a numeração hebraica (massorética), quando difere, fica em versiculos.ref_hebraica.
PRAGMA foreign_keys = ON;

CREATE TABLE meta (chave TEXT PRIMARY KEY, valor TEXT NOT NULL);

CREATE TABLE fontes_dados (
  id INTEGER PRIMARY KEY, nome TEXT NOT NULL, descricao TEXT, url TEXT, uso TEXT
);

-- ---------- Curso ----------
CREATE TABLE cursos (id INTEGER PRIMARY KEY, nome TEXT NOT NULL, plataforma TEXT, professor TEXT);

CREATE TABLE aulas (
  id INTEGER PRIMARY KEY,
  curso_id INTEGER NOT NULL REFERENCES cursos(id),
  numero INTEGER NOT NULL UNIQUE,
  titulo TEXT NOT NULL,
  tema TEXT,
  livro_foco_id INTEGER REFERENCES livros(id),
  arquivo_legenda_original TEXT,
  arquivo_transcricao TEXT,
  duracao TEXT,
  duracao_segundos REAL,
  resumo TEXT
);

-- cada bloco de legenda (cue) com tempo; permite citar "aula N, mm:ss"
CREATE TABLE segmentos (
  id INTEGER PRIMARY KEY,
  aula_id INTEGER NOT NULL REFERENCES aulas(id),
  ordem INTEGER NOT NULL,
  inicio TEXT NOT NULL, fim TEXT NOT NULL,
  inicio_seg REAL NOT NULL,
  texto TEXT NOT NULL,
  UNIQUE(aula_id, ordem)
);

CREATE TABLE transcricoes (
  aula_id INTEGER PRIMARY KEY REFERENCES aulas(id),
  texto_integral TEXT NOT NULL,
  vtt_original TEXT NOT NULL
);

-- ---------- Texto bíblico ----------
CREATE TABLE livros (
  id INTEGER PRIMARY KEY,            -- ordem canônica 1..66
  ordem INTEGER NOT NULL UNIQUE,
  codigo_osis TEXT NOT NULL UNIQUE,  -- Gen, Exod, Ps, John...
  abrev_pt TEXT NOT NULL,
  nome_pt TEXT NOT NULL,
  nome_original TEXT,                -- nome hebraico/grego
  nome_original_translit TEXT,
  testamento TEXT NOT NULL CHECK(testamento IN ('AT','NT')),
  lingua_original TEXT NOT NULL,     -- hebraico (com trechos aramaicos) / grego
  autor_tradicional TEXT,
  n_capitulos INTEGER
);

CREATE TABLE versiculos (
  id INTEGER PRIMARY KEY,
  livro_id INTEGER NOT NULL REFERENCES livros(id),
  capitulo INTEGER NOT NULL,
  versiculo INTEGER NOT NULL,
  ref TEXT NOT NULL UNIQUE,          -- ex.: Gn 1:1
  texto_pt TEXT,                     -- texto do EPUB
  texto_original TEXT,               -- WLC (AT) ou SBLGNT (NT)
  transliteracao TEXT,
  lingua TEXT,                       -- hebraico / aramaico / grego
  ref_hebraica TEXT,                 -- ex.: Sl 51:3 quando difere
  UNIQUE(livro_id, capitulo, versiculo)
);

-- palavra por palavra (cada unidade gráfica do texto original; prefixos separados por "/")
CREATE TABLE palavras_ocorrencias (
  id INTEGER PRIMARY KEY,
  versiculo_id INTEGER NOT NULL REFERENCES versiculos(id),
  ordem INTEGER NOT NULL,
  lingua TEXT NOT NULL,
  escrita_original TEXT NOT NULL,
  escrita_consonantal TEXT,
  transliteracao TEXT,
  translit_fonte TEXT,
  strong_principal TEXT,             -- ex.: H7225, G746
  strong_componentes TEXT,           -- ex.: H9003/H7225 (prefixos + palavra)
  lemma TEXT,
  morfologia TEXT,                   -- código OSHB / MorphGNT
  morfologia_descricao TEXT,
  traducao_literal TEXT,             -- glosa em inglês do STEPBible (TAHOT/TAGNT), quando alinhada
  traducao_pt TEXT,                  -- glosa em português (preenchida nos versículos estudados)
  prefixos TEXT,                     -- ex.: be- (בְּ, prep. "em")
  maqqef_apos INTEGER DEFAULT 0,
  ketiv_qere TEXT,
  fonte TEXT,
  UNIQUE(versiculo_id, ordem)
);
CREATE INDEX ix_po_strong ON palavras_ocorrencias(strong_principal);
CREATE INDEX ix_po_vers ON palavras_ocorrencias(versiculo_id);

-- ---------- Léxico / glossário ----------
CREATE TABLE lexico (
  id INTEGER PRIMARY KEY,
  strong TEXT UNIQUE,                -- H7225, G3056; NULL para termos sem Strong (ex.: sumério)
  lingua TEXT NOT NULL,              -- hebraico, aramaico, grego, egipcio, sumerio, acadiano, ugaritico, latim...
  lema TEXT NOT NULL,                -- transliteração corrigida/usual (reshit)
  escrita_original TEXT,
  transliteracao_strong TEXT,
  pronuncia TEXT,
  raiz TEXT,
  classe_gramatical TEXT,
  definicao_strong TEXT,             -- Strong (inglês)
  definicao_step TEXT,               -- STEPBible TBESH/TBESG (inglês)
  sentidos_pt TEXT,                  -- sentidos em português
  status_verificacao TEXT NOT NULL DEFAULT 'verificado',
  notas TEXT
);

-- como cada termo aparece nas aulas (forma da legenda + explicação do Rodrigo)
CREATE TABLE lexico_mencoes (
  id INTEGER PRIMARY KEY,
  lexico_id INTEGER NOT NULL REFERENCES lexico(id),
  aula_id INTEGER NOT NULL REFERENCES aulas(id),
  tempo TEXT,
  forma_legenda TEXT,                -- como a legenda automática escreveu
  forma_corrigida TEXT,
  explicacao_rodrigo TEXT,           -- paráfrase fiel do que foi dito
  versiculo_id INTEGER REFERENCES versiculos(id),
  status_verificacao TEXT NOT NULL DEFAULT 'verificado',
  notas TEXT
);

-- correções da legenda automática (nomes, termos, referências)
CREATE TABLE correcoes_legenda (
  id INTEGER PRIMARY KEY,
  aula_id INTEGER REFERENCES aulas(id),
  tempo TEXT,
  forma_legenda TEXT NOT NULL,
  forma_corrigida TEXT NOT NULL,
  tipo TEXT,                         -- transliteracao, nome, referencia, palavra_comum
  justificativa TEXT,
  status TEXT DEFAULT 'corrigido'
);

-- ---------- Entidades ----------
CREATE TABLE pessoas (
  id INTEGER PRIMARY KEY, nome TEXT NOT NULL UNIQUE, nome_original TEXT, strong TEXT,
  tipo TEXT,                         -- biblica, historica, erudito, mitologica
  descricao TEXT
);
CREATE TABLE lugares (
  id INTEGER PRIMARY KEY, nome TEXT NOT NULL UNIQUE, nome_original TEXT, descricao TEXT
);
CREATE TABLE povos (
  id INTEGER PRIMARY KEY, nome TEXT NOT NULL UNIQUE, descricao TEXT
);
CREATE TABLE eruditos (
  id INTEGER PRIMARY KEY, nome TEXT NOT NULL UNIQUE, nome_legenda TEXT, periodo TEXT, descricao TEXT
);
CREATE TABLE obras (
  id INTEGER PRIMARY KEY, titulo TEXT NOT NULL UNIQUE, titulo_legenda TEXT, autor_id INTEGER REFERENCES eruditos(id), descricao TEXT
);

CREATE TABLE eventos (
  id INTEGER PRIMARY KEY, nome TEXT NOT NULL UNIQUE, descricao TEXT,
  data_citada TEXT,                  -- como dito na aula
  ano_inicio INTEGER, ano_fim INTEGER, -- anos astronômicos (negativo = a.C.), aproximados
  ordem_narrativa INTEGER,
  periodo TEXT
);
CREATE TABLE evento_versiculos (
  evento_id INTEGER NOT NULL REFERENCES eventos(id),
  versiculo_id INTEGER NOT NULL REFERENCES versiculos(id),
  papel TEXT,                        -- relato principal, paralelo, referencia, alusao
  fonte TEXT,
  PRIMARY KEY (evento_id, versiculo_id)
);
CREATE TABLE datas_citadas (
  id INTEGER PRIMARY KEY, aula_id INTEGER REFERENCES aulas(id), tempo TEXT,
  descricao TEXT NOT NULL, data_texto TEXT, ano_aprox INTEGER,
  evento_id INTEGER REFERENCES eventos(id), pessoa_id INTEGER REFERENCES pessoas(id)
);

CREATE TABLE genealogias (
  id INTEGER PRIMARY KEY,
  pai_id INTEGER NOT NULL REFERENCES pessoas(id),
  filho_id INTEGER NOT NULL REFERENCES pessoas(id),
  relacao TEXT DEFAULT 'pai/filho',
  versiculo_id INTEGER REFERENCES versiculos(id),
  fonte TEXT, notas TEXT
);

CREATE TABLE teorias (
  id INTEGER PRIMARY KEY, nome TEXT NOT NULL UNIQUE, outros_nomes TEXT,
  proponente TEXT, epoca TEXT, tese TEXT,
  posicao_professor TEXT,            -- defende / rejeita / apresenta
  aula_principal INTEGER REFERENCES aulas(id)
);
CREATE TABLE teoria_argumentos (
  id INTEGER PRIMARY KEY, teoria_id INTEGER NOT NULL REFERENCES teorias(id),
  lado TEXT NOT NULL CHECK(lado IN ('pro','contra','descricao')),
  argumento TEXT NOT NULL, aula_id INTEGER REFERENCES aulas(id), tempo TEXT
);
CREATE TABLE teoria_versiculos (
  teoria_id INTEGER NOT NULL REFERENCES teorias(id),
  versiculo_id INTEGER NOT NULL REFERENCES versiculos(id),
  uso TEXT, PRIMARY KEY (teoria_id, versiculo_id, uso)
);

CREATE TABLE paralelos_extrabiblicos (
  id INTEGER PRIMARY KEY, nome TEXT NOT NULL UNIQUE, cultura TEXT, tipo TEXT,
  descricao TEXT, datacao TEXT
);
CREATE TABLE paralelo_versiculos (
  paralelo_id INTEGER NOT NULL REFERENCES paralelos_extrabiblicos(id),
  versiculo_id INTEGER NOT NULL REFERENCES versiculos(id),
  semelhanca TEXT, diferenca TEXT,
  PRIMARY KEY (paralelo_id, versiculo_id)
);

-- estrutura literária (ex.: as sete partes do Gênesis, toledot)
CREATE TABLE estruturas_literarias (
  id INTEGER PRIMARY KEY, livro_id INTEGER REFERENCES livros(id), ordem INTEGER,
  nome TEXT NOT NULL, ref_inicio TEXT, ref_fim TEXT, aula_id INTEGER REFERENCES aulas(id), tempo TEXT, notas TEXT
);

-- ---------- Ligações aula ↔ conteúdo ----------
CREATE TABLE aula_versiculos (
  aula_id INTEGER NOT NULL REFERENCES aulas(id),
  versiculo_id INTEGER NOT NULL REFERENCES versiculos(id),
  tempo TEXT,
  modo TEXT,                         -- citado, lido, analisado_palavra_por_palavra, mencionado, referencia_inferida
  ref_como_dita TEXT,                -- referência como a legenda/fala apresenta
  observacao TEXT,
  PRIMARY KEY (aula_id, versiculo_id, tempo)
);
CREATE TABLE aula_entidades (
  aula_id INTEGER NOT NULL REFERENCES aulas(id),
  entidade_tipo TEXT NOT NULL, entidade_id INTEGER NOT NULL,
  tempo TEXT, contexto TEXT,
  PRIMARY KEY (aula_id, entidade_tipo, entidade_id, tempo)
);

-- ---------- Palavras-chave e cruzamentos ----------
CREATE TABLE tags (id INTEGER PRIMARY KEY, nome TEXT NOT NULL UNIQUE, descricao TEXT);
-- ligação polimórfica: entidade_tipo = nome da tabela (versiculos, lexico, teorias, eventos, pessoas, aulas, paralelos_extrabiblicos...)
CREATE TABLE tag_links (
  tag_id INTEGER NOT NULL REFERENCES tags(id),
  entidade_tipo TEXT NOT NULL,
  entidade_id INTEGER NOT NULL,
  aula_id INTEGER REFERENCES aulas(id),
  PRIMARY KEY (tag_id, entidade_tipo, entidade_id)
);

-- relações/cruzamentos entre quaisquer entidades
CREATE TABLE relacoes (
  id INTEGER PRIMARY KEY,
  origem_tipo TEXT NOT NULL, origem_id INTEGER NOT NULL,
  tipo_relacao TEXT NOT NULL,        -- paralelo_de, cita, alude_a, interpreta, opoe_se_a, mesmo_evento, autor_de, etc.
  destino_tipo TEXT NOT NULL, destino_id INTEGER NOT NULL,
  descricao TEXT,
  fonte TEXT,                        -- aula+tempo ou dataset
  aula_id INTEGER REFERENCES aulas(id), tempo TEXT,
  status TEXT DEFAULT 'afirmado_na_aula'
);
CREATE INDEX ix_rel_o ON relacoes(origem_tipo, origem_id);
CREATE INDEX ix_rel_d ON relacoes(destino_tipo, destino_id);

-- notas de estudo por aula
CREATE TABLE notas_estudo (
  id INTEGER PRIMARY KEY, aula_id INTEGER REFERENCES aulas(id), titulo TEXT, conteudo_md TEXT, arquivo TEXT
);
