from utils.path_tool import get_abs_path
from utils.config_handler import prompt_config
from utils.logger_handler import logger

def loader_rag_prompts():
    try:
        rag_prompt_path = get_abs_path(prompt_config["rag_summarize_prompt_path"])

    except KeyError as e:
        logger.error(f"[load_rag_prompts]在yml中没有配置rag_summarize_prompt_path项")
        raise e
    try:
        return  open(rag_prompt_path,"r", encoding="utf-8").read()
    except Exception as e:
        logger.error(f"[load_rag_prompts]解析RAG总结提示词出错，{str(e)}")

def loader_system_prompts():
    try:
        rag_prompt_path = get_abs_path(prompt_config["main_prompt_path"])

    except KeyError as e:
        logger.error(f"[loader_system_prompts]在yml中没有配置main_prompt_path项")
        raise e
    try:
        return  open(rag_prompt_path,"r", encoding="utf-8").read()
    except Exception as e:
        logger.error(f"[loader_system_prompts]解析system总结提示词出错，{str(e)}")

def loader_report_prompts():
    try:
        rag_prompt_path = get_abs_path(prompt_config["report_prompt_path"])

    except KeyError as e:
        logger.error(f"[loader_report_prompts]在yml中没有配置report_prompt_path项")
        raise e
    try:
        return  open(rag_prompt_path,"r", encoding="utf-8").read()
    except Exception as e:
        logger.error(f"[loader_report_prompts]解析report总结提示词出错，{str(e)}")

if __name__ == '__main__':
    print(loader_report_prompts())


