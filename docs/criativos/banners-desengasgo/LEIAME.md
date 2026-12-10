# Banners da Campanha do Desengasgo (10/12/2026)

Quatro banners da campanha, no mesmo desenho dos banners das turmas (`../banners-turmas-jan-2027/`), para o carrossel
do topo da home. Fica **um por semana**, em rodízio, na frente dos banners das turmas:

| Semana que começa em | Arte | Assunto | Leva a |
|---|---|---|---|
| 10/12, 07/01, 04/02… | `cartaz-*` | Cartaz de desengasgo grátis, em PDF | `/desengasgo/#cartaz` |
| 17/12, 14/01, 11/02… | `estabelecimento-*` | "Tem bar ou restaurante?": cadastro e cartaz com QR | `/desengasgo/#participar` |
| 24/12, 21/01, 18/02… | `apoio-*` | "Sua empresa pode apoiar": pedido de proposta | `/desengasgo/#apoiar` |
| 31/12, 28/01, 25/02… | `passo-a-passo-*` | "Alguém engasgou?": o passo a passo do guia | `/rcp-e-manobra-de-heimlich/#engasgo` |

- **O rodízio é automático, sem publicar de novo.** Na home, os quatro `<a class="hp-banner-turma" data-rodizio>` estão
  na página, e o script do carrossel deixa só o da vez: a vez muda a cada 7 dias, contados de quinta-feira, 10/12/2026
  (meia-noite de Brasília), e volta ao primeiro depois do último. Sem JavaScript, os quatro aparecem no carrossel.
- **Trocar, acrescentar ou tirar um banner:** mexa na lista `BANNERS` do `banner.html`, rode `node render.js`
  (Playwright; gera os PNG de computador, 1920x640, e de celular, 1080x1420), exporte para
  `site/matricula-cursos-presenciais/img/banner-desengasgo-<arte>-{1920,960,celular-1080,celular-540}.webp` (WebP 80) e
  acerte os `<a data-rodizio>` de `site/index.html`. A ordem deles na página é a ordem do rodízio. Para encerrar, tire
  os `<a data-rodizio>` (ou ponha `data-ate` neles, como nos das turmas) e publique a home.
- **Os textos repetem a página `/desengasgo/` (do Palácio Virtual) e o cartaz.** Mudou lá, muda aqui: o prazo da lei
  ("maio de 2027" é a conta da própria página, 180 dias depois de 30/11/2026), os tamanhos do cartaz, o QR, o mapa e a
  prestação de contas. Quando o regulamento da Lei nº 15.556/2026 sair, reveja o banner `estabelecimento`.
- Nenhum banner chama o cartaz de "oficial", e os números de pessoas alcançadas ficaram de fora (a página ainda não
  tem entregas lançadas). Os passos do banner `passo-a-passo` são os do cartaz e do guia, que traz as fontes.
- Imagens: `img/cartaz-em-pe.webp` é o cartaz da campanha (cópia de `public/images/desengasgo/` do Palácio); as duas
  ilustrações são as do guia `/rcp-e-manobra-de-heimlich/`; `img/basico.jpg` é a foto de aula dos banners das turmas.
