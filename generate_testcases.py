import json
from pathlib import Path
from google import genai
from google.genai import types
import time
from datetime import datetime
from pydantic import BaseModel, Field
from paths_dict import source_paths

client = genai.Client()

class TestCase(BaseModel):
    test_id: str
    value: str
    expected_browser_valid: bool

class ResponseSchema(BaseModel):
    test_cases: list[TestCase] = Field(min_length=20, max_length=20)

def combine_source(paths: list[str], output_path=str):
    source_strs = []
    for path in paths:
        path_obj = Path(path)
        path_str = path_obj.read_text(encoding="utf-8")
        source_strs.append(path_str)
    amalgamation = "\nNext code file:\n".join(source_strs)

    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(amalgamation, encoding="utf-8")

def build_prompt(
        template_path: str,
        element_name: str,
        form_name: str,
        supplement_paths: dict = {}
):
    prompt_path = Path(template_path)
    prompt_str = prompt_path.read_text(encoding="utf-8")

    for key in supplement_paths:
        val_path = Path(supplement_paths[key])
        val_path.parent.mkdir(parents=True, exist_ok=True)
        val = val_path.read_text(encoding="utf-8")
        prompt_str = prompt_str.replace(key, val)

    prompt_str = prompt_str.replace("{element_name}", element_name)
    prompt_str = prompt_str.replace("{form_name}", form_name)

    return prompt_str

def main(record, model_name, directory, prompt_type):    
    task_prompt_path = "GEvalSetup/prompts/test_source_only.txt"
    if prompt_type == "comprehensive":
        task_prompt_path = "GEvalSetup/prompts/tests_comprehensive.txt"

    ts = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    combined_source_filename = (
        f"GEvalSetup/{directory}/{record['directory']}/tests/{model_name}/{prompt_type}"
        f"/code.txt")
    test_paths = [
        "GEvalSetup/source/H11.html"
    ]
    source_content = combine_source(record["source"], combined_source_filename)
    if prompt_type == "comprehensive":
        extra_data = {
            "{source_code}": combined_source_filename,
            "{list_of_constraints}": (
                f"GEvalSetup/{directory}/{record['directory']}/constraints/{model_name}/constraints.json"
            )
        }
    else:
        extra_data = {
            "{source_code}": combined_source_filename
        }
    prompt = build_prompt(
        task_prompt_path,
        record["field_identifier"],
        record["form_identifier"],
        supplement_paths=extra_data
    )

    final_prompt_str = (
        f"GEvalSetup/{directory}/{record["directory"]}/tests/{model_name}/{prompt_type}/prompt.txt"
    )

    final_prompt_path = Path(final_prompt_str)
    final_prompt_path.parent.mkdir(parents=True, exist_ok=True)
    final_prompt_path.write_text(prompt, encoding="utf-8")

    for i in range(3):
        response = client.models.generate_content(
            model=model_name,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.0,
                top_p=1.0,        # optional; with temperature 0 it matters little
                seed=42,          # fixed seed for best-effort reproducibility
                response_mime_type="application/json",
                response_schema=ResponseSchema,
            ),
        )

        result = response.parsed
        
        file_str = (
            f"GEvalSetup/{directory}/{record['directory']}/tests/{model_name}/{prompt_type}/"
            f"suite_{i}.json"
        )
        output_path = Path(file_str)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(
            json.dumps(result.model_dump(mode="json"), indent=2, ensure_ascii=False), 
            encoding="utf-8"
        )

    file_str = (
        f"GEvalSetup/{directory}/{record['directory']}/tests/{model_name}/{prompt_type}/metadata.json"
    )
    metadata = {
        "model_name": model_name,
        "prompt_path": task_prompt_path,
        "field_identifier": record["field_identifier"],
        "form_identifier": record["form_identifier"]
    }

    metadata_path = Path(file_str)
    metadata_path.parent.mkdir(parents=True, exist_ok=True)
    metadata_path.write_text(json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8")

if __name__ == "__main__":
    main(source_paths[2], "gemini-3.8-flash", "main", "comprehensive")