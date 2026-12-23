# Banco de estudo bíblico — notas

Arquivo: `/workspace/biblia/biblia_estudo.sqlite` · Esquema: `/workspace/biblia/schema.sql` · Scripts: `/workspace/biblia/scripts/`

## Texto em português
Texto importado do EPUB (31.105 versículos).

Para reconstruir o banco, extrair a pasta `OEBPS/Text` do EPUB para `fontes/epub/Text`.

Títulos de seção, referências cruzadas impressas nos títulos e sobrescritos de salmos anteriores ao versículo 1 não foram importados. 39 versículos têm apenas o texto em português (`texto_original` vazio), por diferenças de numeração ou de edição crítica.

## Fontes dos textos originais
- Hebraico/aramaico: Westminster Leningrad Codex, via Open Scriptures Hebrew Bible (lemas Strong e morfologia).
- Grego: SBLGNT com a morfologia MorphGNT.
- Transliteração e glosa em inglês: STEPBible TAHOT (Gênesis a Deuteronômio) e TAGNT (Novo Testamento). Fora desses trechos, a transliteração foi gerada de forma simplificada, e isso fica indicado em `translit_fonte`.
- Léxico: dicionários de Strong (Open Scriptures) e léxicos do STEPBible (TBESH/TBESG).

## Numeração
Segue a numeração protestante. Quando a numeração massorética é diferente, ela aparece em `versiculos.ref_hebraica`. Por exemplo, Sl 51:1 corresponde a Sl 51:3 no hebraico.

## Consultas (visões prontas)
- `v_palavra_mencoes`: onde cada termo do léxico aparece nas aulas, com tempo e forma da legenda.
- `v_ocorrencias`: todas as ocorrências de um Strong na Bíblia.
- `v_evento_versiculos`: versículos ligados a cada evento.
- `v_tag`: palavras-chave ligadas a qualquer entidade.

## Como reconstruir
```
cd /workspace/biblia/scripts
python3 import_textos.py && python3 fill_greek_strong.py && python3 import_lexico_base.py && python3 import_aulas.py
python3 catalogo_parte1.py && python3 catalogo_parte2a.py && python3 catalogo_parte2b.py && python3 catalogo_parte2c.py
```

## Limitações
- As legendas são automáticas e trazem só o áudio. O hebraico e o grego dos slides não estão nelas, por isso os textos originais vêm das bases de dados.
- Os termos de outras línguas antigas (zep tepi, Dilmun, edin, Enuma Elish, Tiamat, Adapa, Alulim, ankh, Khnum) não foram conferidos em fontes primárias e estão marcados como não verificados.
- Algumas correções de nomes são prováveis, mas não confirmadas. Elas estão marcadas como "provável" em `correcoes_legenda`.
- `traducao_pt` (glosa em português palavra por palavra) só foi preenchida nos versículos estudados: Gn 1:1, Gn 1:2, Dt 32:10 e Gn 2:4. A glosa em inglês do STEPBible está em `traducao_literal`.
- 5.854 palavras hebraicas/aramaicas não têm Strong principal. São sobretudo preposições com sufixo (לָ/הֶם, ב֖/וֹ), que a OSHB marca só com a letra da preposição. Há também 12 palavras gregas sem Strong.
- Na aula 5, a legenda entre 08:23 e 08:53 tem só "É muita coincidência, não é?". Pode faltar ali a citação bíblica sobre o sábado.
- Alguns versículos foram ligados a aulas ou eventos por inferência, quando a fala cita o conteúdo sem dar o número. O campo `modo` indica "referencia_inferida".
