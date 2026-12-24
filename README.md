# Publicador do Mestre Corvo

Publica os Reels do @mestrecorvo_ pela API oficial do Instagram. Codigo aberto (MIT; a licenca vale para o codigo, nao para os videos).

## Preparar (uma vez, no computador)

1. **Instagram:** deixe o @mestrecorvo_ como conta profissional, tipo Criador de conteudo.
2. **Meta:** entre em developers.facebook.com, crie um app e escolha o caso de uso do Instagram (gerenciar mensagens e conteudo).
3. No app, abra **API setup with Instagram login**. Adicione o @mestrecorvo_ e aceite o convite no Instagram, se ele pedir.
4. Confira se a permissao `instagram_business_content_publish` esta incluida e toque em **Generate token**.
5. **GitHub:** neste repositorio, abra Settings > Secrets and variables > Actions > New repository secret. Nome: `IG_TOKEN`. Valor: a chave.

Nunca coloque a chave em arquivo, conversa ou print. Os nomes dos menus da Meta podem mudar.

## Publicar

1. Abra **Actions > Publicar no Instagram > Run workflow**.
2. Escolha o video e rode em **testar**. O Instagram confere tudo e nada e publicado.
3. Deu certo? Rode de novo em **publicar**.

Ele so publica no @mestrecorvo_, nao repete um post com a mesma legenda e marca o aviso de conteudo feito com IA.

## Cuidados

- O repositorio precisa ser publico, porque o Instagram baixa o video por link. Quem achar o link ve o video antes da estreia.
- A chave vale 60 dias. Quando vencer, gere outra e troque o segredo `IG_TOKEN`.
