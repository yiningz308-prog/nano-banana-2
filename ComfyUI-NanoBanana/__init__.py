from .nano_banana_node import NanoBanana2Node

NODE_CLASS_MAPPINGS = {
    "NanoBanana2Generator": NanoBanana2Node
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "NanoBanana2Generator": "Nano-Banana-2 图像生成"
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']