# Narração

## Voz

1. **Preferida:** a voz do criador, gravada ou clonada a partir de amostra com consentimento registrado.
2. **Alternativa aprovada pelo criador:** voz sintética de licença comercial, escolhida uma vez e mantida no canal. Usar a mesma voz em todos os vídeos de uma série.
3. Voz sintética nunca imita uma pessoa real sem consentimento dela.

## Texto de gravação e tempos

No Content Lab, a pessoa lê somente o texto dos blocos `narration`, agrupado por capítulos; títulos de capítulo/bloco, cenas, direção e fontes não são narrados. A voz de IA do app é sempre a voz clonada do criador com consentimento.

Com o áudio final montado, solicitar a transcrição conforme [Content Lab](../../diazverso-contentlab/SKILL.md) com Whisper `large-v3` completo em português, com início/fim por palavra. Aguardar a conclusão antes da edição e consultar `narration_transcript` para sincronizar os elementos com a fala real. Falha preserva a montagem e permite retomar com `narration_transcribe`; não substituir por estimativas do texto.

## Direção

- Tom de conversa com um amigo que entende do assunto: opinativo, irônico quando o contexto pede, sem locução épica, sem gritar e sem leitura de trailer.
- Ritmo calmo e conversacional como base, com variações de intensidade, pausas e ênfases quando a ideia pedir. Não fixar palavras/minuto sem amostra real aprovada. Estimar duração apenas por tempo medido da fala comparável, distinguindo pausas e cenas sem narrador; sincronizar pelo áudio final.
- Períodos naturais, com respiração e clareza, não limitados pela pontuação dos beats. Números e nomes ditos como se fala ("mil novecentos e noventa e seis" pode virar "em noventa e seis" quando natural).
- Revisar pronúncia de nomes estrangeiros (personagens, editoras, criadores) antes de gerar; corrigir com grafia fonética na fala, nunca no roteiro aprovado.

## Comparar direção de voz

Quando for necessário testar voz e houver áudio autorizado, comparar o mesmo trecho curto em três direções, mantendo texto, fatos, ordem, voz e condições de escuta: (A) calma, (B) conversa solta, (C) storytelling com picos seletivos. Conferir clareza, naturalidade, respiração, ênfase, adequação ao assunto e vontade de continuar; medir duração/ritmo real quando possível. Escolher com o criador, não pela maior velocidade ou dramatização. Sem áudio, apenas indicar as intenções de leitura e avaliar o texto; não declarar escuta, medição nem voz aprovada.

## Mix

- Nível da voz e mix final: seguir o [mix preferido](../../diazverso-decupagem/references/musica.md) (voz +4 dB, trilha −11 dB); medir e escutar a prévia.
- Para música sob a fala, seguir [música](../../diazverso-decupagem/references/musica.md), sem impor um segundo padrão de nível/ducking nesta referência.
- Escuta completa obrigatória antes da aprovação: medição de LUFS não substitui ouvir.
