$py = python -c "import sys; print(sys.executable)"

python bratko_kopec.py `
    --engine "$py" `
    --arg=minimind_play.py `
    --arg=--weights `
    --arg=".\assets\minimind_chess_trained.pt" `
    --option Temperature=0 `
    --movetime 5000 `
    --json minimind_bk.json
