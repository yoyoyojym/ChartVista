#!/bin/bash
# ============================================================
# Pipeline1 总入口脚本
# 
# 使用方法:
#   ./run.sh                           # 使用默认输入和输出，运行所有步骤 (1a-5d)
#   ./run.sh -i /path/to/image.png     # 指定输入图片
#   ./run.sh -o /path/to/output/       # 指定输出目录
#   ./run.sh -s 1a                     # 只运行 step 1a（生成表格代码）
#   ./run.sh -s 1a,1b,1c,1d            # 运行 step 1 的所有子步骤（1a-1d）
#   ./run.sh -s 5a                     # 只运行 step 5a（增强表格）
#   ./run.sh -s 3a,4a,5a               # 运行表格的完整处理流程：美化→分析→增强
#   ./run.sh -s all                    # 运行所有步骤 (1a-5d)
#
# ============================================================

set -e  # 遇到错误时停止
source /mnt/dolphinfs/ssd_pool/docker/user/hadoop-hldy-nlp/3A/multimodal/jiayimeng02/minconda3/bin/activate base
conda activate paper
# 获取脚本所在目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# 默认配置
DEFAULT_INPUT="$SCRIPT_DIR/sample_data1/start.png"
DEFAULT_OUTPUT_DIR="$SCRIPT_DIR/sample_data1/generate"

# 解析参数
INPUT_IMAGE=""
OUTPUT_DIR=""
STEPS=""

while getopts "i:o:s:h" opt; do
    case $opt in
        i)
            INPUT_IMAGE="$OPTARG"
            ;;
        o)
            OUTPUT_DIR="$OPTARG"
            ;;
        s)
            STEPS="$OPTARG"
            ;;
        h)
            echo "Usage: $0 [-i input_image] [-o output_dir] [-s steps]"
            echo ""
            echo "Options:"
            echo "  -i    Input image path (default: $DEFAULT_INPUT)"
            echo "  -o    Output directory (default: $DEFAULT_OUTPUT_DIR)"
            echo "  -s    Steps to run (e.g., '1a', '1a,1b', '3a,4a,5a', 'all')"
            echo "        Default: all steps"
            echo ""
            echo "Steps:"
            echo "  1a: Generate HTML table code (Gemini)"
            echo "  1b: Generate bar chart code (Gemini)"
            echo "  1c: Generate pie chart code (Gemini)"
            echo "  1d: Generate line chart code (Gemini)"
            echo "  2a: Execute table code"
            echo "  2b: Execute bar chart code"
            echo "  2c: Execute pie chart code"
            echo "  2d: Execute line chart code"
            echo "  3a: Beautify table (Nano)"
            echo "  3b: Beautify bar chart (Nano)"
            echo "  3c: Beautify pie chart (Nano)"
            echo "  3d: Beautify line chart (Nano)"
            echo "  4a: Analyze table and generate enhancement suggestions JSON (Gemini)"
            echo "  4b: Analyze bar chart and generate enhancement suggestions JSON (Gemini)"
            echo "  4c: Analyze pie chart and generate enhancement suggestions JSON (Gemini)"
            echo "  4d: Analyze line chart and generate enhancement suggestions JSON (Gemini)"
            echo "  5a: Enhance table with patterns/visuals (Nano)"
            echo "  5b: Enhance bar chart with patterns/visuals (Nano)"
            echo "  5c: Enhance pie chart with patterns/visuals (Nano)"
            echo "  5d: Enhance line chart with patterns/visuals (Nano)"
            echo ""
            echo "Examples:"
            echo "  $0 -s 1a             # Only generate HTML table code"
            echo "  $0 -s 1a,1b,1c,1d    # Generate all code (step1_code)"
            echo "  $0 -s 2a,2b,2c,2d    # Execute all chart code (step2_execute)"
            echo "  $0 -s 3a,3b,3c,3d    # Beautify all charts (step3_beautify)"
            echo "  $0 -s 4a,4b,4c,4d    # Analyze all charts (step4_analyze)"
            echo "  $0 -s 5a,5b,5c,5d    # Enhance all charts (step5_enhance)"
            echo "  $0 -s all            # Run all steps (1a-5d)"
            exit 0
            ;;
        \?)
            echo "Invalid option: -$OPTARG" >&2
            exit 1
            ;;
    esac
done

# 设置默认值
INPUT_IMAGE="${INPUT_IMAGE:-$DEFAULT_INPUT}"
OUTPUT_DIR="${OUTPUT_DIR:-$DEFAULT_OUTPUT_DIR}"
STEPS="${STEPS:-all}"

# 创建输出目录
mkdir -p "$OUTPUT_DIR"

# 日志文件
LOG_FILE="$OUTPUT_DIR/pipeline.log"

# 日志函数
log() {
    local timestamp=$(date '+%Y-%m-%d %H:%M:%S')
    echo "[$timestamp] $1" | tee -a "$LOG_FILE"
}

log_header() {
    echo "" | tee -a "$LOG_FILE"
    echo "============================================================" | tee -a "$LOG_FILE"
    log "$1"
    echo "============================================================" | tee -a "$LOG_FILE"
}

# 解析步骤
parse_steps() {
    local steps_str="$1"
    local result=()
    
    if [ "$steps_str" = "all" ]; then
        result=(1a 1b 1c 1d 2a 2b 2c 2d 3a 3b 3c 3d 4a 4b 4c 4d 5a 5b 5c 5d)
    else
        # 处理逗号分隔
        IFS=',' read -ra parts <<< "$steps_str"
        for part in "${parts[@]}"; do
            # 处理范围 (e.g., 1-4)，只支持纯数字范围
            if [[ "$part" =~ ^([0-9]+)-([0-9]+)$ ]]; then
                start="${BASH_REMATCH[1]}"
                end="${BASH_REMATCH[2]}"
                for ((i=start; i<=end; i++)); do
                    result+=($i)
                done
            else
                # 单个步骤（支持 5a, 5b, 5c）
                result+=($part)
            fi
        done
    fi
    
    echo "${result[@]}"
}

# 运行单个步骤
run_step() {
    local step_num=$1
    local exit_code=0
    
    case $step_num in
        1a)
            log_header "Running Step 1a: Generate HTML Table Code"
            python3 "$SCRIPT_DIR/step1_code/step1a_code_table.py" -i "$INPUT_IMAGE" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        1b)
            log_header "Running Step 1b: Generate Bar Chart Code"
            python3 "$SCRIPT_DIR/step1_code/step1b_code_bar.py" -i "$INPUT_IMAGE" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        1c)
            log_header "Running Step 1c: Generate Pie Chart Code"
            python3 "$SCRIPT_DIR/step1_code/step1c_code_pie.py" -i "$INPUT_IMAGE" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        1d)
            log_header "Running Step 1d: Generate Line Chart Code"
            python3 "$SCRIPT_DIR/step1_code/step1d_code_line.py" -i "$INPUT_IMAGE" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        2a)
            log_header "Running Step 2a: Execute Table Code"
            python3 "$SCRIPT_DIR/step2_execute/step2a_exec_table.py" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        2b)
            log_header "Running Step 2b: Execute Bar Chart Code"
            python3 "$SCRIPT_DIR/step2_execute/step2b_exec_bar.py" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        2c)
            log_header "Running Step 2c: Execute Pie Chart Code"
            python3 "$SCRIPT_DIR/step2_execute/step2c_exec_pie.py" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        2d)
            log_header "Running Step 2d: Execute Line Chart Code"
            python3 "$SCRIPT_DIR/step2_execute/step2d_exec_line.py" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        3a)
            log_header "Running Step 3a: Beautify Table"
            python3 "$SCRIPT_DIR/step3_beautify/step3a_beautify_table.py" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        3b)
            log_header "Running Step 3b: Beautify Bar Chart"
            python3 "$SCRIPT_DIR/step3_beautify/step3b_beautify_bar.py" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        3c)
            log_header "Running Step 3c: Beautify Pie Chart"
            python3 "$SCRIPT_DIR/step3_beautify/step3c_beautify_pie.py" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        3d)
            log_header "Running Step 3d: Beautify Line Chart"
            python3 "$SCRIPT_DIR/step3_beautify/step3d_beautify_line.py" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        4a)
            log_header "Running Step 4a: Analyze Table and Generate Enhancement Suggestions JSON"
            python3 "$SCRIPT_DIR/step4_analyze/step4a_analyze_table.py" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        4b)
            log_header "Running Step 4b: Analyze Bar Chart and Generate Enhancement Suggestions JSON"
            python3 "$SCRIPT_DIR/step4_analyze/step4b_analyze_bar.py" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        4c)
            log_header "Running Step 4c: Analyze Pie Chart and Generate Enhancement Suggestions JSON"
            python3 "$SCRIPT_DIR/step4_analyze/step4c_analyze_pie.py" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        4d)
            log_header "Running Step 4d: Analyze Line Chart and Generate Enhancement Suggestions JSON"
            python3 "$SCRIPT_DIR/step4_analyze/step4d_analyze_line.py" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        5a)
            log_header "Running Step 5a: Enhance Table with Patterns/Visuals"
            python3 "$SCRIPT_DIR/step5_enhance/step5a_enhance_table.py" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        5b)
            log_header "Running Step 5b: Enhance Bar Chart with Patterns/Visuals"
            python3 "$SCRIPT_DIR/step5_enhance/step5b_enhance_bar.py" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        5c)
            log_header "Running Step 5c: Enhance Pie Chart with Patterns/Visuals"
            python3 "$SCRIPT_DIR/step5_enhance/step5c_enhance_pie.py" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        5d)
            log_header "Running Step 5d: Enhance Line Chart with Patterns/Visuals"
            python3 "$SCRIPT_DIR/step5_enhance/step5d_enhance_line.py" -o "$OUTPUT_DIR" || exit_code=$?
            ;;
        *)
            log "Unknown step: $step_num"
            exit_code=1
            ;;
    esac
    
    if [ $exit_code -eq 0 ]; then
        log "Step $step_num completed successfully!"
    else
        log "Step $step_num failed with exit code $exit_code"
    fi
    
    return $exit_code
}

# 主流程
main() {
    log_header "Pipeline1 Started"
    log "Input image: $INPUT_IMAGE"
    log "Output directory: $OUTPUT_DIR"
    log "Steps to run: $STEPS"
    
    # 检查输入文件
    if [ ! -f "$INPUT_IMAGE" ]; then
        log "ERROR: Input image not found: $INPUT_IMAGE"
        exit 1
    fi
    
    # 解析要运行的步骤
    steps_to_run=($(parse_steps "$STEPS"))
    log "Parsed steps: ${steps_to_run[*]}"
    
    # 运行每个步骤
    failed_steps=()
    for step in "${steps_to_run[@]}"; do
        if ! run_step $step; then
            failed_steps+=($step)
            log "WARNING: Step $step failed, continuing with next step..."
        fi
        echo ""
    done
    
    # 总结
    log_header "Pipeline1 Summary"
    log "Total steps: ${#steps_to_run[@]}"
    log "Failed steps: ${#failed_steps[@]}"
    
    if [ ${#failed_steps[@]} -eq 0 ]; then
        log "SUCCESS: All steps completed successfully!"
        log "Output directory: $OUTPUT_DIR"
        echo ""
        file_count=$(ls -1 "$OUTPUT_DIR" | wc -l)
        echo "Generated files ($file_count files):"
        echo "----------------------------------------"
        ls -1 "$OUTPUT_DIR"
        echo "----------------------------------------"
        exit 0
    else
        log "WARNING: Some steps failed: ${failed_steps[*]}"
        exit 1
    fi
}

# 运行主流程
main
