import qrcode

url = "https://is.mbccomputer.co.kr/front/home"

data = qrcode.make(url)

data.save("qrcode.png")
