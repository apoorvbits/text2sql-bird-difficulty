cd /content/t2s
export T2S_BIRD_DIR=/content/t2s/data/dev_20240627
until grep -q TIER1_DONE logs/tier1.log; do sleep 30; done
echo "START qwen14b $(date)" >> logs/tier2.log
python run_inference.py --model qwen2.5-coder:14b-instruct-q4_K_M --tag qwen14b >> logs/run_qwen14b.log 2>&1
ollama stop qwen2.5-coder:14b-instruct-q4_K_M
python evaluate.py --tag qwen14b >> logs/run_qwen14b.log 2>&1
python evaluate.py --tag qwen14b --gold data/dev_20251106.json >> logs/run_qwen14b.log 2>&1
echo "END qwen14b $(date)" >> logs/tier2.log
echo TIER2A_DONE >> logs/tier2.log
