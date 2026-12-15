# Painel de Cotações: como colocar no ar (grátis)

Você vai usar o GitHub para guardar os arquivos, rodar o robô a cada hora e mostrar a página. Leva uns 10 minutos e não precisa saber programar.

## O que tem aqui

- `index.html`: a página que você abre no celular e no computador.
- `update.py`: o robô que busca as cotações e as notícias.
- `.github/workflows/atualizar.yml`: manda o robô rodar a cada hora.

## Passo a passo

1. **Crie uma conta grátis** em github.com (se ainda não tiver).
2. **Crie um repositório novo**: clique em "New repository", dê o nome `cotacoes`, marque **Public** e clique em "Create repository".
3. **Envie os arquivos**: na página do repositório, clique em "uploading an existing file". Arraste **a pasta inteira deste zip, já descompactada** (incluindo a pasta escondida `.github`) e clique em "Commit changes".
   - Se a pasta `.github` não for enviada, crie o arquivo pela tela: "Add file" > "Create new file", digite o nome `.github/workflows/atualizar.yml` e cole o conteúdo do arquivo.
4. **Ligue a página**: vá em "Settings" > "Pages". Em "Branch", escolha `main` e a pasta `/ (root)`, e clique em "Save". Depois de 1 a 2 minutos aparece o endereço da sua página, algo como `https://seu-usuario.github.io/cotacoes/`.
5. **Rode o robô pela primeira vez**: vá na aba "Actions", clique em "Atualizar cotações" e depois em "Run workflow". Se o GitHub pedir, clique em "I understand my workflows, go ahead and enable them".
6. **Abra o endereço da página** (passo 4). Depois de uns 2 minutos as cotações aparecem. Salve o endereço nos favoritos do celular e do computador.

A partir daí o robô roda sozinho a cada hora.

## Para saber

- **Dólar e euro:** as fontes gratuitas não entregam o histórico da última hora dessas moedas. O gráfico delas começa vazio e vai se completando a cada hora. A máxima e a mínima aparecem com poucos pontos no início. No fim de semana o painel mostra o último valor e avisa que o mercado está fechado.
- **Notícias:** todo dia, na primeira rodada depois das 5h (horário de Brasília), o robô junta as 3 manchetes mais recentes de cada moeda, com data, fonte e link. São manchetes, não um resumo escrito por inteligência artificial, porque isso exigiria uma chave paga.
- **O aviso de 7%:** aparece no topo da página quando uma moeda sobe ou cai mais de 7% em relação a 24 horas atrás. Ele só aparece com a página aberta.
- **Horário:** o GitHub nem sempre roda no minuto exato e pode atrasar alguns minutos.
- **Se parar de atualizar:** o GitHub desliga robôs de repositórios parados por muito tempo. Entre em "Actions" de vez em quando e, se estiver desligado, clique em "Enable workflow". Também dá para rodar na mão com "Run workflow".
- **Privacidade:** o repositório é público, mas só guarda preços e notícias. Não há dado seu.
