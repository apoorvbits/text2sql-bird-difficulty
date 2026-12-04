cd /content/t2s
export T2S_BIRD_DIR=/content/t2s/data/dev_20240627
until grep -q TIER2A_DONE logs/tier2.log 2>/dev/null; do sleep 30; done
echo "START qwen7b_noev $(date)" >> logs/tier2.log
python run_inference.py --model qwen2.5-coder:7b-instruct-q4_K_M --tag qwen7b_noev --noevidence >> logs/run_qwen7b_noev.log 2>&1
ollama stop qwen2.5-coder:7b-instruct-q4_K_M
python evaluate.py --tag qwen7b_noev >> logs/run_qwen7b_noev.log 2>&1
echo "END qwen7b_noev $(date)" >> logs/tier2.log
echo TIER2B_DONE >> logs/tier2.log
