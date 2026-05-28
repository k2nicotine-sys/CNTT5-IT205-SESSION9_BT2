express_order = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

express_order.append("GE104")
print(express_order)
express_order.insert(0, "GE100-FAST")
print(express_order)
express_order[2] = "GE102-UPDATED"
print(express_order)
express_order.remove("GE103-CANCEL")
print(express_order)
current_order = express_order.pop(0)
print("Danh sách đơn hàng còn lại:", express_order)
print("Đơn hàng đang giao:", current_order)