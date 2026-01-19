from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

model_dir = "/Users/shuaizi/workspace/my-pytorch-project/transform/models/uer/gpt2-chinese-cluecorpussmall/models--uer--gpt2-chinese-cluecorpussmall/snapshots/c2c0249d8a2731f269414cc3b22dff021f8e07a3"

model = AutoModelForCausalLM.from_pretrained(model_dir)
tokenizer = AutoTokenizer.from_pretrained(model_dir)

# 构建调用模型的客户端
generator = pipeline("text-generation", model=model, tokenizer= tokenizer)

output = generator("你好，我是一款语言模型")



print(output)


# https://www.bilibili.com/video/BV1KTQcYUEeT?spm_id_from=333.788.player.switch&vd_source=6168478c7df4ee5b5bf25a9316fedadc&p=3