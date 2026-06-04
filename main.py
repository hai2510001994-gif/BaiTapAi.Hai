from flask import Flask, request, render_template_string

app = Flask(__name__)

faq = {
    "tour 3n2đ đà lạt dành cho ai": "Tour được thiết kế riêng cho sinh viên và người trẻ, lịch trình nhẹ nhàng, phù hợp cả người đi Đà Lạt lần đầu.",
    "giá tour khoảng bao nhiêu": "Giá phụ thuộc số lượng người và thời gian đi, nhưng tụi mình tối ưu cho sinh viên. Bạn có thể inbox để tụi mình báo giá chi tiết theo nhóm.",
    "tour đã bao gồm những gì": "Thường bao gồm xe di chuyển khứ hồi, homestay 2 đêm, một số bữa ăn, vé tham quan các điểm chính và hướng dẫn viên đi cùng.",
    "có được tự do thời gian không": "Có khung giờ cố định cho hoạt động chung, ngoài ra tụi mình luôn chừa thời gian tự do để bạn tự đi café, chụp hình hoặc khám phá.",
    "nhóm mình chỉ có 2–3 người thì có đi được không": "Được. Nhóm nhỏ vẫn có thể ghép đoàn hoặc thiết kế lịch trình riêng.",
    "có ưu đãi gì cho nhóm đông": "Nhóm từ 4 người trở lên thường được giảm giá hoặc tặng thêm dịch vụ.",
    "lịch trình có bao gồm săn mây, café view đẹp không": "Có. Tụi mình ưu tiên các điểm săn mây, quán café và góc chụp hình đang hot.",
    "chuẩn bị đồ như thế nào": "Bạn nên mang áo ấm, áo mưa mỏng, giày thể thao, ít đồ dễ phối và một số thuốc cơ bản.",
    "làm sao để đặt tour": "Bạn chỉ cần inbox fanpage hoặc để lại số điện thoại, tụi mình sẽ gọi tư vấn và gửi lịch trình."
}

html = """
<!DOCTYPE html>
<html>
<head>
  <title>Chatbot Tour Đà Lạt</title>
</head>
<body>
  <h2>Chatbot Quảng Cáo Tour Đà Lạt 3N2Đ</h2>
  <div id="chat"></div>
  <input id="msg" placeholder="Nhập câu hỏi..."/>
  <button onclick="send()">Gửi</button>
  <script>
    function send(){
      let msg = document.getElementById("msg").value;
      fetch("/chat", {
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({message:msg})
      }).then(r=>r.json()).then(d=>{
        document.getElementById("chat").innerHTML += "<p><b>Bạn:</b> "+msg+"</p>";
        document.getElementById("chat").innerHTML += "<p><b>Bot:</b> "+d.reply+"</p>";
      });
    }
  </script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html)

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message", "").lower()
    for key, answer in faq.items():
        if key in user_input:
            return {"reply": answer}
    return {"reply": "Xin lỗi, mình chưa có thông tin này. Bạn có thể inbox để được tư vấn thêm."}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
