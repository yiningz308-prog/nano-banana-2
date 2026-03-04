import torch
import requests
import json
import base64
import numpy as np
from PIL import Image
from io import BytesIO

class NanoBanana2Node:
    def __init__(self):
        pass
    
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                # API 基础配置
                "api_url": ("STRING", {"default": "https://api.your-provider.com/v1/images/generations"}),
                "api_key": ("STRING", {"default": "Bearer YOUR_API_KEY"}),
                "prompt": ("STRING", {"multiline": True, "default": "一只可爱的猫"}),
                "model": ("STRING", {"default": "nano-banana-2"}),
                # 对应 OpenAPI 中的枚举值
                "aspect_ratio": (["1:1", "4:3", "3:4", "16:9", "9:16", "2:3", "3:2", "4:5", "5:4", "21:9"],),
                "image_size": (["1K", "2K", "4K"], {"default": "1K"}),
                "response_format": (["b64_json", "url"], {"default": "b64_json"}),
            },
            "optional": {
                "image_url": ("STRING", {"default": ""}), # 参考图 URL
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "generate_image"
    CATEGORY = "NanoBanana"

    def generate_image(self, api_url, api_key, prompt, model, aspect_ratio, image_size, response_format, image_url=""):
        headers = {
            "Authorization": api_key,
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": model,
            "prompt": prompt,
            "aspect_ratio": aspect_ratio,
            "image_size": image_size,
            "response_format": response_format
        }

        # 如果提供了参考图 URL
        if image_url.strip():
            payload["image"] = [image_url]

        response = requests.post(api_url, headers=headers, json=payload)
        
        if response.status_code != 200:
            raise Exception(f"API 错误: {response.status_code} - {response.text}")

        resp_json = response.json()
        
        # 处理返回结果 (假设遵循 OpenAI 标准格式: data[0].b64_json 或 data[0].url)
        try:
            if response_format == "b64_json":
                img_data = base64.b64decode(resp_json['data'][0]['b64_json'])
                image = Image.open(BytesIO(img_data)).convert("RGB")
            else:
                img_url = resp_json['data'][0]['url']
                img_response = requests.get(img_url)
                image = Image.open(BytesIO(img_response.content)).convert("RGB")
        except (KeyError, IndexError):
            raise Exception("API 返回格式不匹配，请检查模型响应。")
        
        # 将 PIL 图像转换为 ComfyUI 兼容的 Tensor
        image_np = np.array(image).astype(np.float32) / 255.0
        image_tensor = torch.from_numpy(image_np)[None,]
        
        return (image_tensor,)