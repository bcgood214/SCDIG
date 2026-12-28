from pathlib import Path
import json
from google import genai
from google.genai import types
import time
from datetime import datetime
from pydantic import BaseModel, Field
from paths_dict import source_paths

client = genai.Client()

class Constraint(BaseModel):
    constraint: str
    confidence: float = Field(ge=0.0, le=1.0)


class ResponseModel(BaseModel):
    data: list[Constraint]

def build_prompt(
        template_path: str,
        element_name: str,
        form_name: str,
        source_code_paths: list[str]
):
    path = Path(template_path)
    template_str = path.read_text(encoding="utf-8")

    template_str = template_str.replace("{element_name}", element_name)
    template_str = template_str.replace("{form_name}", form_name)

    source_strs = []
    for source in source_code_paths:
        source_path = Path(source)
        x = source_path.read_text(encoding="utf-8")
        source_strs.append("Next code file: \n")
        source_strs.append(x)
    
    source_str = "\n### Next element ###\n".join(source_strs)
    template_str = template_str.replace("{source_code}", source_str)

    return template_str

def gen_timestamp():
    t = time.time()
    timestamp = datetime.fromtimestamp(t)
    return timestamp

def call_model(
        master_directory: str,
        directory_id: str,
        model_name: str,
        prompt_template_path: str,
        element_name: str,
        form_name: str,
        source_code_paths: list[str]
):
    prompt = build_prompt(prompt_template_path, element_name, form_name, source_code_paths)
    ts = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    response = client.models.generate_content(
        model=model_name,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.0,
            top_p=1.0,        # optional; with temperature 0 it matters little
            seed=42,          # fixed seed for best-effort reproducibility
            response_mime_type="application/json",
            response_schema=ResponseModel,
        ),
    )

    result = response.parsed

    file_str = f"GEvalSetup/{master_directory}/{directory_id}/constraints/{model_name}/constraints.json"
    file_path = Path(file_str)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(
        json.dumps(result.model_dump(mode="json"), indent=2, ensure_ascii=False), 
        encoding="utf-8"
    )

    metadata = {
        "model_name": model_name,
        "prompt_path": prompt_template_path,
        "input_element": element_name,
        "form_identifier": form_name,
        "source_code_used": source_code_paths,
        "timestamp": ts
    }
    metadata_str = f"GEvalSetup/{master_directory}/{directory_id}/constraints/{model_name}/metadata.json"
    metadata_path = Path(metadata_str)
    metadata_path.parent.mkdir(parents=True, exist_ok=True)
    metadata_path.write_text(json.dumps(metadata, indent=3, ensure_ascii=False), encoding="utf-8")

def main(record, model_name, directory):
    call_model(
        directory,
        record["directory"],
        model_name,
        "GEvalSetup/prompts/generate_constraints.txt",
        record["field_identifier"],
        record["form_identifier"],
        record["source"]
    )

if __name__ == "__main__":
    source_record = source_paths[2] # literary magazine index
    main(
        source_record,
        "gemini-3.5-flash-lite",
        "testing"
    )
