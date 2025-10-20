import boto3
import json
import base64
from io import BytesIO
import sys
sys.path.append("../Libs")
import Libs as glib 


def get_image_understanding_request_body(prompt, image_bytes, mask_prompt=None, negative_prompt=None):
    input_image_base64 = glib.get_base64_from_bytes(image_bytes)
    prompt="""
        "Quán nhậu, nhà hàng phải là những nơi phục vụ những món ăn, đồ uống có cồn như bia, rượu",
        "Phía trước quán sẽ phải có bảng hiệu bao gồm thông tin quán, logo của các thương hiệu bia như bia Sài Gòn và một số thương hiệu bia khác..."
        "Tên quán thường là 'quán nhậu, 'quán nướng', 'nhà hàng tiệc cưới','quán hải sản', 'quán nhậu'",
        "Trong quán sẽ đặt những tủ lạnh, thùng, két bên trong chứa bia Sài Gòn",
        "Hình ảnh quán phải thể hiện rõ ràng, không mờ những thông tin phía trên",
        "Bảng hiệu của quán phải thể hiện rõ ràng thông tin của quán",
        "Trong quán thường đặt những chiếc bàn, ghế, không gian rộng rãi, thoáng mát",
        "Trên bàn phải có chai bia, ly, chén, dĩa, menu..."
    """

    body = {
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 10000,
        "temperature": 0,
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": "image/jpeg", 
                            "data": input_image_base64,
                        },
                    },
                    {
                        "type": "text",
                        "text":  prompt + "{ isBar: 'có/không', is_SG_beer: 'có/không', explain:""}" + " Chỉ trả về định dạng file .json",

                    }
                ],
            }
        ],
    }
    
    return json.dumps(body)



def get_response_from_model(prompt_content=None, image_bytes=None, mask_prompt=None):
    session = boto3.Session()
    
    bedrock = session.client(service_name='bedrock-runtime') 
    body = get_image_understanding_request_body(prompt_content, image_bytes, mask_prompt=mask_prompt)
    
    response = bedrock.invoke_model_with_response_stream(body=body, modelId="anthropic.claude-3-5-sonnet-20240620-v1:0", contentType="application/json", accept="application/json")
    stream = response['body']
    if stream:
        for event in stream:
            chunk = event.get('chunk')
            if chunk:
                 delta = json.loads(chunk.get('bytes').decode()).get("delta")
                 if delta:
                     yield delta.get("text")    

