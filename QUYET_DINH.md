# Sổ quyết định

| # | Frame, vật | Câu hỏi | Đã chốt | Người ghi |
|---|---|---|---|---|
| 1 | Mọi frame | Toạ độ point cloud có đi theo xe ghi hình không? | Không. Point cloud đã ghép về một hệ toạ độ cố định (xe đỗ giữ nguyên x, y qua các frame), còn xe ghi hình tiến khoảng 0,8 m/frame (x≈2,0 ở frame 3, x≈5,2 ở frame 7). Vật đứng yên giữ nguyên khối; khoảng cách 40 m tính từ vị trí xe ở frame đó, không tính từ gốc toạ độ. | Lâm (STT 2) |
| 2 | Mọi frame | Vật có dưới 10 điểm LiDAR ở một frame thì có gán không? | Không gán ở frame đó (theo GUIDELINE §1), kể cả khi frame trước/sau có. Ví dụ: Car đỗ sau Car (23,8; 6,15) ở frame 7 chỉ còn 8 điểm; người áo trắng (20,5; −9,2) ở frame 4 chỉ còn 3 điểm vì bị cột che. Phase 2 nối qua chỗ trống bằng **Occluded**. | Lâm (STT 2) |
| 3 | Frame 6–7, người ngoài cùng bên phải nhóm 5 người | Vật đã ra khỏi khung ảnh camera nhưng LiDAR vẫn thấy? | Không gán (GUIDELINE: chỉ gán vật nhìn thấy trong ảnh). Vật nằm một phần ngoài mép ảnh thì vẫn gán và đặt `truncated = có`. | Lâm (STT 2) |
| 4 | Frame 3–7, hàng xe đỗ bên trái sau Car (31,95; 6,30) | Hai xe đỗ phía sau, chỉ thấy một phần, có gán không? | Gán khi có từ 10 điểm trở lên: xe tại x≈36,2 gán từ frame 5 (frame 3–4 bị che, dưới 10 điểm); xe tại x≈40,1 gán từ frame 3 (chỉ thấy mặt trước). Hướng lấy giống các xe đỗ cạnh bên (quay đầu về phía xe ghi hình, yaw ≈ −3,08), kích thước theo Car cạnh bên; `occlusion = 2`, `uncertain = có`. | Lâm (STT 2) |
| 5 | Frame 3–7, (27,4; 6,1) và cụm cao trên mui xe tại x≈44 | Cụm điểm cao, đứng yên giữa hai xe đỗ là vật gì? | Thân cây và tán cây (cùng hàng với cây tại x≈9 và x≈19,4), không gán. | Lâm (STT 2) |
| 6 | Frame 3–5, người áo trắng xa bên phải (37,9; −14,3) | Có gán không? | Không gán: trong khối người chỉ có 2–9 điểm, phần còn lại là bụi cây phía sau. | Lâm (STT 2) |
| 7 | Mọi frame, xe buýt giữa đường | Xe buýt gán lớp nào (GUIDELINE không có Bus)? | Theo bản của STT 1: `Truck`, kích thước 11 × 2,55 × 2,9. **Cần cả nhóm chốt lại**, vì GUIDELINE định nghĩa Truck là "xe tải, đầu kéo". | Lâm (STT 2) |
