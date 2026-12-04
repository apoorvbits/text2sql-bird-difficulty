cd /content/t2s
export T2S_BIRD_DIR=/content/t2s/data/dev_20240627
for spec in "qwen2.5-coder:7b-instruct-q4_K_M qwen7b" "qwen2.5-coder:3b-instruct-q4_K_M qwen3b" "llama3.1:8b-instruct-q4_K_M llama8b"; do
  set -- $spec
  echo "START $2 $(date)" >> logs/tier1.log
  python run_inference.py --model $1 --tag $2 >> logs/run_$2.log 2>&1
  ollama stop $1
  python evaluate.py --tag $2 >> logs/run_$2.log 2>&1
  python evaluate.py --tag $2 --gold data/dev_20251106.json >> logs/run_$2.log 2>&1
  echo "END $2 $(date)" >> logs/tier1.log
done
echo TIER1_DONE >> logs/tier1.log
