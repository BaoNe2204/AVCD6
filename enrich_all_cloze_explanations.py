# -*- coding: utf-8 -*-
import json, re

CLOZE_UPDATES = {
    # ==================== EXAM 1 ====================
    "e1_q31": {
        "topic": "Cụm động từ: Get away",
        "translation": "Mùa xuân năm ngoái, bạn bè và tôi đã quyết định đi nghỉ xả hơi rời xa thành phố trong vài ngày.",
        "why": "Cụm động từ 'get away from somewhere' có nghĩa là đi du lịch nghỉ dưỡng, thoát khỏi áp lực cuộc sống nơi thành phố ồn ào.",
        "wrong": "• take away: mang đi, lấy đi (take away food - đồ ăn mang về)\n• do away with: bãi bỏ, xóa bỏ\n• make away with: tẩu thoát cùng món đồ trộm cắp",
        "tip": "⚡ MẸO 3S: Thấy '_____ away from the city' (đi nghỉ xả hơi) → Chọn ngay 'get' (get away)!"
    },
    "e1_q32": {
        "topic": "Quy định cấm đoán: Mustn't",
        "translation": "Du khách tuyệt đối không được xả rác trên đường mòn, và mọi đám lửa phải được dập tắt trước khi rời khu cắm trại.",
        "why": "'mustn't + V' diễn tả sự CẤM ĐOÁN theo nội quy bắt buộc của vườn quốc gia (không được phép xả rác).",
        "wrong": "• must: bắt buộc phải làm (nếu chọn must thì thành 'phải xả rác' - vô lý)\n• don't have to: không bắt buộc (không cần làm nhưng làm cũng không sao - sai quy định cấm)\n• might: có lẽ (không dùng cho quy định)",
        "tip": "⚡ MẸO 3S: Nội quy bảo vệ môi trường cấm xả rác ('park rules / leave rubbish') → Chọn ngay 'mustn't'!"
    },
    "e1_q33": {
        "topic": "Cấu trúc Go + V-ing",
        "translation": "Vào buổi sáng đầu tiên, chúng tôi đã đi bộ đường dài dã ngoại dọc theo con đường mòn dẫn tới thác nước.",
        "why": "Cấu trúc 'go + V-ing' dùng để diễn tả các hoạt động thể thao, giải trí ngoài trời (go hiking: đi bộ dã ngoại; go swimming; go camping).",
        "wrong": "• hike: động từ nguyên mẫu (sau went/go không đi với V nguyên thể)\n• to hiking: sai ngữ pháp (không có to + Ving ở đây)\n• hiked: động từ quá khứ",
        "tip": "⚡ MẸO 3S: Thấy 'went / go _____ along a path' → Hoạt động leo núi dã ngoại chọn ngay 'hiking' (Go + V-ing)!"
    },
    "e1_q34": {
        "topic": "Từ vựng: Exhausted (Kiệt sức)",
        "translation": "Một người bạn, người chưa từng tập thể dục nhiều, đã sớm kiệt sức và cần phải nghỉ ngơi.",
        "why": "Tính từ 'exhausted' = cực kỳ mệt mỏi, kiệt sức sau khi phải leo một đoạn đường dốc khó khăn ('difficult climb') và cần nghỉ ('needed to rest').",
        "wrong": "• starving: đói lả, đói cồn cào (ngữ cảnh câu đang nói về mệt do vận động)\n• tiny: bé xíu\n• spicy: cay nồng",
        "tip": "⚡ MẸO 3S: Trước đó có 'climb difficult' (leo dốc khó) + sau đó 'needed to rest' (cần nghỉ ngơi) → Chọn ngay 'exhausted' (kiệt sức)!"
    },
    "e1_q35": {
        "topic": "Câu điều kiện loại 3",
        "translation": "Nếu chúng tôi đã xem dự báo thời tiết trước khi khởi hành, chúng tôi đã biết rằng trời sẽ có mưa to.",
        "why": "Vế kết quả là 'would have known' (would have + V3) diễn tả điều trái với quá khứ → Vế If phải chia Quá khứ hoàn thành: 'had + V3/ed' ('had checked').",
        "wrong": "• checked: quá khứ đơn (chỉ dùng cho If loại 2)\n• would check: không dùng would trong mệnh đề If\n• have checked: hiện tại hoàn thành (sai thì)",
        "tip": "⚡ MẸO 3S: Vế sau có 'would have + V3' (would have known) → Vế If bắt buộc chọn 'had + V3/ed' (had checked)!"
    },
    "e1_q36": {
        "topic": "Cấu trúc Decide + To V",
        "translation": "Ngày hôm sau, thời tiết cải thiện nên chúng tôi quyết định đi theo một lộ trình dài hơn.",
        "why": "Động từ 'decide' luôn đi kèm với động từ nguyên mẫu có to: 'decide + to V' (quyết định làm gì). 'take a route' = đi theo lộ trình.",
        "wrong": "• take: động từ nguyên mẫu không to (sau decide phải có to)\n• taking: dạng V-ing (decide không đi với V-ing)\n• took: động từ quá khứ",
        "tip": "⚡ MẸO 3S: Sau động từ 'decided' → Chọn ngay 'to V' ('to take')!"
    },
    "e1_q37": {
        "topic": "Sự thật hiển nhiên: Is home to",
        "translation": "Người hướng dẫn viên nói rằng vườn quốc gia này là nơi cư trú của nhiều loài chim và động vật quý hiếm.",
        "why": "Cụm 'be home to...' (là ngôi nhà / nơi cư trú của...). Dù trong câu gián tiếp, nhưng sự thật hiển nhiên luôn đúng ở hiện tại thì động từ to-be vẫn giữ ở hiện tại đơn 'is' (chủ ngữ 'the park' số ít).",
        "wrong": "• are: dùng cho chủ ngữ số nhiều (the park là số ít)\n• be: nguyên mẫu không chia\n• were: quá khứ (không dùng cho chân lý/sự thật khách quan)",
        "tip": "⚡ MẸO 3S: Chủ ngữ 'the park' số ít + diễn tả sự thật khách quan của vườn quốc gia → Chọn 'is'!"
    },
    "e1_q38": {
        "topic": "Động từ khuyết thiếu: May be",
        "translation": "Anh ấy cũng giải thích rằng một số khu vực có thể bị đóng cửa trong mùa sinh sản để bảo vệ động vật hoang dã.",
        "why": "'may be + closed (tính từ/phân từ)' diễn tả khả năng có thể xảy ra trong mùa sinh sản. Cần động từ to-be đứng trước phân từ 'closed'.",
        "wrong": "• can: thiếu động từ 'be' (sau can phải có be đứng trước closed)\n• must have: thiếu 'been' và sai ngữ cảnh thời gian\n• have: thiếu 'been'",
        "tip": "⚡ MẸO 3S: Đứng trước tính từ/phân từ 'closed' chỉ khả năng → Cần 'may be'!"
    },
    "e1_q39": {
        "topic": "Cấu trúc Recommend + V-ing",
        "translation": "Tôi đặc biệt khuyên bạn nên đến thăm vườn quốc gia này cho bất kỳ ai yêu thích các hoạt động ngoài trời.",
        "why": "Cấu trúc 'recommend + V-ing' được dùng khi khuyên hoặc gợi ý một hành động chung chung mà không có tân ngữ chỉ người đứng liền sau.",
        "wrong": "• visit: V nguyên mẫu không to\n• to visit: chỉ dùng khi có tân ngữ chỉ người (recommend someone to do something)\n• visited: quá khứ",
        "tip": "⚡ MẸO 3S: Sau 'recommend' không có người đứng liền → Chọn ngay 'V-ing' ('visiting')!"
    },
    "e1_q40": {
        "topic": "Câu điều kiện loại 2",
        "translation": "Nếu tôi có dịp quay lại đó lần nữa, tôi chắc chắn sẽ mang theo một chiếc áo khoác chống nước.",
        "why": "Mệnh đề If chia quá khứ đơn 'If I went there again' (giả định ở hiện tại/tương lai) → Mệnh đề chính phải dùng 'would + V' ('would take').",
        "wrong": "• will: chỉ dùng cho If loại 1\n• did: trợ động từ quá khứ đơn (không đi với take nguyên thể)\n• have: sai cấu trúc",
        "tip": "⚡ MẸO 3S: Vế If chia quá khứ đơn 'went' → Vế chính chọn ngay 'would'!"
    },

    # ==================== EXAM 2 ====================
    "e2_q31": {
        "topic": "Collocation: Have an effect on",
        "translation": "Họ được biết rằng rác thải nhựa đang gây ra tác động nghiêm trọng lên các loài chim biển.",
        "why": "Cụm danh từ cố định: 'have an effect on / upon something' = có tác động, ảnh hưởng đến ai/cái gì.",
        "wrong": "• reason: lý do (đi với giới từ for)\n• cause: nguyên nhân (đi với giới từ of)\n• result: kết quả (đi với giới từ in / of)",
        "tip": "⚡ MẸO 3S: Cụm từ kinh điển: 'have a serious _____ ON' → Chọn ngay 'effect' (have an effect on)!"
    },
    "e2_q32": {
        "topic": "Bị động quá khứ: Was covered with",
        "translation": "Khi họ đến nơi, bãi biển ngập tràn chai lọ và túi ni-lông.",
        "why": "Cấu trúc bị động: 'be covered with something' = được bao phủ/ngập tràn bởi cái gì. Sự việc ở quá khứ đơn ('arrived') và chủ ngữ 'the beach' là danh từ số ít nên dùng 'was'.",
        "wrong": "• is: hiện tại đơn (sai thì câu chuyện kể quá khứ)\n• were: dùng cho chủ ngữ số nhiều\n• has been: hiện tại hoàn thành",
        "tip": "⚡ MẸO 3S: Chủ ngữ 'the beach' số ít + thời gian quá khứ 'arrived' → Chọn 'was' ('was covered with')!"
    },
    "e2_q33": {
        "topic": "Bị động quá khứ đơn: Was sorted",
        "translation": "Các học sinh làm việc theo nhóm, và từng mẩu rác đều được phân loại cẩn thận trước khi đem đi tái chế.",
        "why": "Rác thải không tự phân loại mà phải 'được phân loại' (thể bị động: be + V3/ed). Chủ ngữ 'every piece of rubbish' là danh từ số ít, thì quá khứ đơn → 'was sorted'.",
        "wrong": "• has sort: sai ngữ pháp (sau has phải là V3)\n• had sorting: sai ngữ pháp\n• sorted: thể chủ động (rác không tự phân loại)",
        "tip": "⚡ MẸO 3S: Rác được con người phân loại (Bị động số ít quá khứ) → Chọn 'was sorted'!"
    },
    "e2_q34": {
        "topic": "Cấu trúc Avoid + V-ing",
        "translation": "Người hướng dẫn viên giải thích rằng mọi người nên tránh sử dụng đồ nhựa dùng một lần.",
        "why": "Động từ 'avoid' (tránh) luôn luôn đòi hỏi một danh động từ theo sau: 'avoid + V-ing'.",
        "wrong": "• used: dạng quá khứ\n• use: V nguyên mẫu\n• to use: avoid không đi với to V",
        "tip": "⚡ MẸO 3S: Sau động từ 'avoid' bắt buộc phải là 'V-ing' → Chọn ngay 'using'!"
    },
    "e2_q35": {
        "topic": "Thì quá khứ đơn: Rescued",
        "translation": "Họ cũng đến thăm một trung tâm thiên nhiên nhỏ, nơi họ tìm hiểu cách các tình nguyện viên địa phương đã giải cứu các loài động vật bị thương.",
        "why": "Mệnh đề kể lại hoạt động đã diễn ra trong quá khứ song song với chuyến đi ('visited', 'learned') → Dùng thì quá khứ đơn 'rescued'.",
        "wrong": "• are rescued: bị động hiện tại (tình nguyện viên là người thực hiện giải cứu, không phải bị giải cứu)\n• rescuing: dạng V-ing thiếu trợ động từ\n• rescue: hiện tại đơn",
        "tip": "⚡ MẸO 3S: Toàn bộ câu chuyện kể ở quá khứ ('visited / learned') → Chọn 'rescued'!"
    },
    "e2_q36": {
        "topic": "Cụm liên động từ: Get worse",
        "translation": "'Chúng ta nên quay về thôi,' người hướng dẫn nói, 'bởi vì thời tiết có thể trở nên tồi tệ hơn.'",
        "why": "Cụm 'get worse' = trở nên tồi tệ/xấu hơn. Sau modal verb 'could' bắt buộc là động từ nguyên mẫu không chia 'get'.",
        "wrong": "• gets: chia ngôi thứ 3 (sau could không chia)\n• got: quá khứ (sau could dùng nguyên mẫu)\n• getting: dạng V-ing",
        "tip": "⚡ MẸO 3S: Sau 'could' dùng V nguyên thể: 'could get worse' (trở nên tồi tệ hơn) → Chọn 'get'!"
    },
    "e2_q37": {
        "topic": "Thì hoàn thành: Been on a trip",
        "translation": "Một học sinh nói rằng cô chưa bao giờ tham gia một chuyến đi bổ ích như vậy trước đây.",
        "why": "Cấu trúc: 'she'd never been on a trip' (she had never been on...) = chưa từng tham gia/đi một chuyến đi nào. 'be on a trip' = đi du lịch/dã ngoại.",
        "wrong": "• go: sau had never phải là V3/ed\n• going: dạng V-ing\n• be: nguyên mẫu",
        "tip": "⚡ MẸO 3S: Thấy 'she'd never _____ on a trip' (quá khứ hoàn thành) → Chọn 'been' ('been on a trip')!"
    },
    "e2_q38": {
        "topic": "Collocation: Keep raising awareness",
        "translation": "Họ hứa sẽ tiếp tục nâng cao nhận thức về ô nhiễm môi trường tại trường học.",
        "why": "Cấu trúc: 'keep + V-ing' (tiếp tục làm gì) kết hợp với cụm collocation 'raise awareness' (nâng cao nhận thức) → 'keep raising awareness'.",
        "wrong": "• rising: nội động từ (tự tăng lên, không có tân ngữ 'awareness' theo sau)\n• growing: phát triển, lớn lên\n• doing: không đi với awareness",
        "tip": "⚡ MẸO 3S: Cụm từ vàng 'RAISE AWARENESS' (nâng cao nhận thức). Sau keep dùng V-ing → Chọn 'raising'!"
    },
    "e2_q39": {
        "topic": "Câu điều kiện loại 2: Took part in",
        "translation": "Nếu có nhiều người hơn tham gia vào các dự án như thế này, các bãi biển sẽ sạch sẽ hơn nhiều.",
        "why": "Vế kết quả dùng 'would be cleaner' (would + V) → Vế If phải chia quá khứ đơn: 'took part in' (tham gia).",
        "wrong": "• will take: tương lai đơn (chỉ dùng cho If loại 1)\n• take: hiện tại đơn\n• would take: không dùng would trong vế If",
        "tip": "⚡ MẸO 3S: Vế sau có 'would be' → Vế If chọn quá khứ đơn 'took' ('took part in')!"
    },
    "e2_q40": {
        "topic": "Quá khứ hoàn thành bị động: Had been collected",
        "translation": "Tính đến cuối ngày hôm đó, hơn 20 bao rác đã được thu gom xong xuôi.",
        "why": "Dấu hiệu 'By the end of the day' (tính đến một mốc thời gian trong quá khứ) + thể bị động của việc thu gom rác → Dùng Quá khứ hoàn thành bị động: 'had been + V3/ed' ('had been collected').",
        "wrong": "• have been: hiện tại hoàn thành (sai mốc thời gian quá khứ)\n• were: quá khứ đơn (chưa nhấn mạnh tính hoàn thành trước mốc thời gian)\n• are being: hiện tại tiếp diễn",
        "tip": "⚡ MẸO 3S: Dấu hiệu 'By the end of...' trong quá khứ → Chọn ngay 'had been' ('had been collected')!"
    },

    # ==================== EXAM 3 ====================
    "e3_q31": {
        "topic": "Collocation: Have an effect on",
        "translation": "Họ được biết rằng rác thải nhựa đang gây ra tác động nghiêm trọng lên các loài chim biển.",
        "why": "Cụm danh từ cố định: 'have an effect on / upon something' = gây ra tác động/ảnh hưởng lên cái gì.",
        "wrong": "• reason: lý do (đi với for)\n• cause: nguyên nhân (đi với of)\n• result: kết quả (đi với in)",
        "tip": "⚡ MẸO 3S: Thấy 'have a serious _____ ON' → Chọn ngay 'effect' (have an effect on)!"
    },
    "e3_q32": {
        "topic": "Bị động quá khứ: Was covered with",
        "translation": "Khi họ đến nơi, bãi biển ngập tràn chai lọ và túi ni-lông.",
        "why": "Cấu trúc bị động ở quá khứ: 'the beach was covered with' (bãi biển bị phủ kín bởi...). Chủ ngữ số ít 'the beach'.",
        "wrong": "• is: hiện tại\n• were: số nhiều\n• has been: hiện tại hoàn thành",
        "tip": "⚡ MẸO 3S: Chủ ngữ 'the beach' số ít + quá khứ 'arrived' → Chọn 'was'!"
    },
    "e3_q33": {
        "topic": "Bị động quá khứ đơn: Was sorted",
        "translation": "Các học sinh làm việc theo nhóm, và từng mảnh rác đều được phân loại cẩn thận trước khi đem đi tái chế.",
        "why": "Thể bị động: 'was sorted' (được phân loại). Chủ ngữ 'every piece of rubbish' là số ít.",
        "wrong": "• has sort: sai ngữ pháp\n• had sorting: sai ngữ pháp\n• sorted: thể chủ động",
        "tip": "⚡ MẸO 3S: Rác được phân loại (Bị động số ít) → Chọn 'was sorted'!"
    },
    "e3_q34": {
        "topic": "Cấu trúc Avoid + V-ing",
        "translation": "Người hướng dẫn viên giải thích rằng mọi người nên tránh sử dụng đồ nhựa dùng một lần.",
        "why": "Sau động từ 'avoid' (tránh) bắt buộc là danh động từ 'V-ing' ('avoid using').",
        "wrong": "• used: quá khứ\n• use: nguyên mẫu\n• to use: sai cấu trúc",
        "tip": "⚡ MẸO 3S: Thấy 'avoid' → Chọn ngay 'V-ing' ('using')!"
    },
    "e3_q35": {
        "topic": "Động từ sau help: Help to rescue",
        "translation": "Họ cũng đến thăm một trung tâm thiên nhiên, nơi họ tìm hiểu cách các tình nguyện viên giúp giải cứu động vật bị thương.",
        "why": "Cấu trúc: 'help (to) V' = giúp làm việc gì. Trong đề thi này đáp án là động từ nguyên mẫu 'rescue'.",
        "wrong": "• rescued: quá khứ\n• are rescued: bị động hiện tại\n• rescuing: dạng V-ing",
        "tip": "⚡ MẸO 3S: Tình nguyện viên giải cứu động vật → Chọn 'rescue'!"
    },
    "e3_q36": {
        "topic": "Cụm liên động từ: Get worse",
        "translation": "'Chúng ta nên quay về thôi,' người hướng dẫn nói, 'bởi vì thời tiết có thể trở nên tồi tệ hơn.'",
        "why": "Cụm 'get worse' = trở nên xấu hơn. Sau modal verb 'could' dùng nguyên mẫu 'get'.",
        "wrong": "• gets: chia thì\n• got: quá khứ\n• getting: dạng V-ing",
        "tip": "⚡ MẸO 3S: Sau 'could' dùng V nguyên thể: 'could get worse' → Chọn 'get'!"
    },
    "e3_q37": {
        "topic": "Thì hoàn thành: Been on a trip",
        "translation": "Một học sinh nói rằng cô chưa bao giờ tham gia một chuyến đi bổ ích như vậy trước đây.",
        "why": "Cấu trúc thì hoàn thành: 'had never been on a trip'.",
        "wrong": "• go: nguyên mẫu\n• going: V-ing\n• be: nguyên mẫu",
        "tip": "⚡ MẸO 3S: 'had never _____ on a trip' → Chọn 'been'!"
    },
    "e3_q38": {
        "topic": "Collocation: Keep raising awareness",
        "translation": "Họ hứa sẽ tiếp tục nâng cao nhận thức về ô nhiễm môi trường tại trường học.",
        "why": "Cụm từ cố định 'raise awareness' (nâng cao nhận thức). Sau keep dùng V-ing → 'keep raising awareness'.",
        "wrong": "• rising: tự tăng, không có tân ngữ\n• growing: phát triển\n• doing: không đi với awareness",
        "tip": "⚡ MẸO 3S: Cụm từ vàng 'RAISE AWARENESS' → Chọn 'raising'!"
    },
    "e3_q39": {
        "topic": "Câu điều kiện loại 2: Took part in",
        "translation": "Nếu có nhiều người hơn tham gia vào các dự án như thế này, các bãi biển sẽ sạch sẽ hơn nhiều.",
        "why": "Vế kết quả là 'would be cleaner' → Vế If chia quá khứ đơn: 'took part in' (tham gia).",
        "wrong": "• will take: tương lai\n• take: hiện tại\n• would take: sai vị trí",
        "tip": "⚡ MẸO 3S: Vế sau có 'would be' → Vế If chọn quá khứ đơn 'took'!"
    },
    "e3_q40": {
        "topic": "Quá khứ hoàn thành bị động: Had been collected",
        "translation": "Tính đến cuối ngày hôm đó, hơn 20 bao rác đã được thu gom xong xuôi.",
        "why": "Dấu hiệu 'By the end of the day' + bị động → Quá khứ hoàn thành bị động: 'had been collected'.",
        "wrong": "• have been: hiện tại hoàn thành\n• were: quá khứ đơn\n• are being: hiện tại tiếp diễn",
        "tip": "⚡ MẸO 3S: Dấu hiệu 'By the end of...' trong quá khứ → Chọn ngay 'had been'!"
    },

    # ==================== EXAM 4 ====================
    "e4_q31": {
        "topic": "Cụm động từ: Get away",
        "translation": "Mùa thu năm ngoái, một nhóm sinh viên đại học đã quyết định đi nghỉ rời xa thành phố bận rộn để tham gia chiến dịch dọn rác.",
        "why": "Cụm từ 'get away from the busy city' = đi nghỉ ngơi/rời xa thành phố bận rộn.",
        "wrong": "• take: không đi với away from city mang nghĩa nghỉ dưỡng\n• do: không dùng\n• make: không dùng",
        "tip": "⚡ MẸO 3S: '_____ away from the city' → Chọn ngay 'get' (get away)!"
    },
    "e4_q32": {
        "topic": "Bị động quá khứ đơn: Were informed",
        "translation": "Trước khi lên đường, họ đã được thông báo về những quy định nghiêm ngặt của khu bảo tồn.",
        "why": "Sinh viên được người khác phổ biến thông tin (thể bị động: be + V3/ed). Chủ ngữ 'they' (số nhiều) ở quá khứ đơn → 'were informed'.",
        "wrong": "• was: dùng cho chủ ngữ số ít (they là số nhiều)\n• are: hiện tại đơn\n• had been: không cần thiết",
        "tip": "⚡ MẸO 3S: Chủ ngữ 'they' số nhiều + thể bị động ở quá khứ → Chọn 'were' ('were informed')!"
    },
    "e4_q33": {
        "topic": "Quy định cấm đoán: Mustn't",
        "translation": "Chẳng hạn, du khách tuyệt đối không được vứt bất kỳ mẩu rác nào trên các bãi biển.",
        "why": "'mustn't + V' = tuyệt đối không được phép làm (theo quy định nghiêm ngặt 'strict regulations' của khu bảo tồn).",
        "wrong": "• don't have to: không cần thiết (không bắt buộc)\n• might: có lẽ\n• should: nên (ngược nghĩa)",
        "tip": "⚡ MẸO 3S: Quy định nghiêm cấm vứt rác ('strict regulations / drop litter') → Chọn ngay 'mustn't'!"
    },
    "e4_q34": {
        "topic": "Cấu trúc Go + V-ing: Go hiking",
        "translation": "Vào buổi sáng đầu tiên, nhóm đã đi bộ dọc bờ biển để thu gom các hộp nhựa và lưới đánh cá.",
        "why": "Cấu trúc 'go hiking' = đi bộ đường dài dã ngoại/khám phá.",
        "wrong": "• hike: V nguyên mẫu\n• to hike: sai ngữ pháp sau went\n• hiked: quá khứ",
        "tip": "⚡ MẸO 3S: 'went _____ along the shoreline' → Chọn ngay 'hiking' (go + V-ing)!"
    },
    "e4_q35": {
        "topic": "Từ vựng: Breathtaking (Đẹp ngoạn mục)",
        "translation": "Phong cảnh vùng ven biển đẹp đến nghẹt thở, nhưng công việc tay chân lại đầy thử thách.",
        "why": "Tính từ 'breathtaking' = đẹp ngoạn mục, đẹp đến choáng ngợp (dùng để miêu tả phong cảnh thiên nhiên 'coastal scenery').",
        "wrong": "• raw: sống, thô sơ\n• bitter: đắng ngắt, cay đắng\n• guilty: có tội, tội lỗi",
        "tip": "⚡ MẸO 3S: Đi kèm miêu tả phong cảnh 'scenery was _____' → Chọn ngay 'breathtaking' (đẹp ngoạn mục)!"
    },
    "e4_q36": {
        "topic": "Từ vựng: Completely exhausted",
        "translation": "Một sinh viên, người đã nhiều tháng không tập thể dục, đã sớm cảm thấy hoàn toàn kiệt sức và cần nghỉ ngơi.",
        "why": "Cụm 'felt completely exhausted' = cảm thấy hoàn toàn kiệt sức sau khi lao động nặng nhọc và cần nghỉ ('needed a rest').",
        "wrong": "• freezing: lạnh cóng\n• starving: đói lả\n• spicy: cay",
        "tip": "⚡ MẸO 3S: Không tập thể dục + làm việc vất vả cần nghỉ ('needed a rest') → Chọn 'exhausted' (kiệt sức)!"
    },
    "e4_q37": {
        "topic": "Câu điều kiện loại 3: Had checked",
        "translation": "Nếu cả nhóm đã xem dự báo thời tiết sớm hơn, họ đã mang theo áo khoác chống nước.",
        "why": "Vế kết quả là 'would have brought' (would have + V3) → Vế If phải chia Quá khứ hoàn thành: 'had checked'.",
        "wrong": "• checked: quá khứ đơn (If loại 2)\n• check: hiện tại đơn\n• would check: sai cấu trúc",
        "tip": "⚡ MẸO 3S: Vế sau có 'would have brought' → Vế If chọn ngay 'had + V3/ed' ('had checked')!"
    },
    "e4_q38": {
        "topic": "Sự thật hiển nhiên: Is home to",
        "translation": "Người hướng dẫn viên giải thích rằng vườn quốc gia này là nơi cư trú của một số loài chim có nguy cơ tuyệt chủng.",
        "why": "Cụm 'be home to...' (là nơi cư trú của...). Sự thật khách quan về vườn quốc gia giữ nguyên ở hiện tại đơn 'is'.",
        "wrong": "• was: quá khứ\n• be: nguyên mẫu\n• were: số nhiều",
        "tip": "⚡ MẸO 3S: 'the park _____ home to' diễn tả sự thật hiển nhiên → Chọn 'is'!"
    },
    "e4_q39": {
        "topic": "Câu điều kiện loại 2: Would be",
        "translation": "Anh ấy nói thêm rằng nếu có nhiều người hơn tham gia vào các dự án bảo tồn, môi trường ven biển sẽ sạch sẽ và an toàn hơn nhiều.",
        "why": "Vế If chia quá khứ đơn 'if more people took part in...' → Vế kết quả phải dùng 'would be' (would + V).",
        "wrong": "• will be: loại 1\n• are: hiện tại đơn\n• had been: quá khứ hoàn thành",
        "tip": "⚡ MẸO 3S: Vế If chia quá khứ 'took' → Vế chính chọn ngay 'would be'!"
    },
    "e4_q40": {
        "topic": "Collocation: Keep raising awareness",
        "translation": "Các sinh viên rất hài lòng với những gì họ đạt được, và họ hứa sẽ tiếp tục nâng cao nhận thức về bảo vệ môi trường tại trường học.",
        "why": "Cụm từ cố định 'raise awareness' (nâng cao nhận thức). Sau động từ 'keep' dùng V-ing → 'keep raising awareness'.",
        "wrong": "• rising: nội động từ, không có tân ngữ\n• growing: phát triển\n• doing: làm",
        "tip": "⚡ MẸO 3S: Cụm từ vàng 'RAISE AWARENESS' (nâng cao nhận thức) → Chọn 'raising'!"
    },

    # ==================== EXAM 5 ====================
    "e5_q31": {
        "topic": "Giới từ: Go on a trip",
        "translation": "Mùa hè năm ngoái, bạn bè và tôi đã quyết định đi một chuyến du lịch đến dãy núi Rocky.",
        "why": "Cụm giới từ cố định: 'go on a trip' = đi du lịch, đi một chuyến đi.",
        "wrong": "• in: không đi với go in a trip\n• at: không dùng\n• for: go for a walk (đi dạo) chứ không dùng go for a trip",
        "tip": "⚡ MẸO 3S: Cụm từ cố định: 'go _____ a trip' → Chọn ngay giới từ 'on' (go on a trip)!"
    },
    "e5_q32": {
        "topic": "Từ vựng: Scenery (Phong cảnh)",
        "translation": "Phong cảnh ở đó đẹp đến nghẹt thở, với những cây thông khổng lồ và những hồ nước trong xanh.",
        "why": "Danh từ 'scenery' = phong cảnh thiên nhiên (núi non, cây cối, hồ nước). Cụm 'The scenery was breathtaking' rất quen thuộc.",
        "wrong": "• vision: tầm nhìn, thị lực\n• look: cái nhìn, vẻ ngoài\n• appearance: diện mạo bên ngoài",
        "tip": "⚡ MẸO 3S: Có cây thông ('pine trees') + hồ nước trong xanh ('blue lakes') → Chọn danh từ phong cảnh 'scenery'!"
    },
    "e5_q33": {
        "topic": "Câu điều kiện loại 3: Had brought",
        "translation": "Nếu chúng tôi đã mang theo một tấm bản đồ chuẩn, chúng tôi đã không bị lạc đường trong rừng.",
        "why": "Vế kết quả là 'wouldn't have lost' (wouldn't have + V3) → Vế If phải chia Quá khứ hoàn thành: 'had + V3/ed' ('had brought').",
        "wrong": "• bring: hiện tại\n• brought: quá khứ đơn (If loại 2)\n• have brought: hiện tại hoàn thành",
        "tip": "⚡ MẸO 3S: Vế sau có 'wouldn't have lost' → Vế If chọn ngay 'had + V3/ed' ('had brought')!"
    },
    "e5_q34": {
        "topic": "Từ vựng: Absolutely exhausted",
        "translation": "Chúng tôi đã đi bộ suốt nhiều giờ và hoàn toàn kiệt sức.",
        "why": "Tính từ 'exhausted' = kiệt sức. Cụm 'absolutely exhausted' = hoàn toàn kiệt sức sau khi đi bộ nhiều giờ ('walked for hours').",
        "wrong": "• filthy: cực kỳ dơ bẩn, bẩn thỉu\n• starving: đói lả\n• boiling: cực kỳ nóng nực",
        "tip": "⚡ MẸO 3S: Đi bộ nhiều giờ liền ('walked for hours') → Chọn tính từ kiệt sức 'exhausted'!"
    },
    "e5_q35": {
        "topic": "Từ vựng: Temperature was dropping",
        "translation": "Chúng tôi nhanh chóng gom củi và nhóm lửa để giữ ấm vì nhiệt độ đang tụt giảm rất nhanh.",
        "why": "Cụm 'temperature was dropping' = nhiệt độ đang giảm xuống/hạ thấp (trời trở lạnh vào ban đêm trên núi).",
        "wrong": "• heating: đang nóng lên (ngược nghĩa, nếu nóng thì không cần đốt lửa giữ ấm)\n• warming: đang ấm dần lên (ngược nghĩa)\n• freezing: thường dùng it is freezing chứ không dùng temperature was freezing",
        "tip": "⚡ MẸO 3S: Phải nhóm lửa để giữ ấm ('built a fire to keep warm') vì nhiệt độ đang tụt giảm → Chọn 'dropping'!"
    },
    "e5_q36": {
        "topic": "Câu gián tiếp: Were doing",
        "translation": "Anh ấy hỏi chúng tôi rằng chúng tôi đang làm gì ở một nơi quá xa con đường mòn chính như vậy.",
        "why": "Câu gián tiếp kể lại ở quá khứ: câu trực tiếp 'What are you doing?' lùi thì thành 'what we were doing'. Chủ ngữ 'we' đi với to-be 'were'.",
        "wrong": "• are: chưa lùi thì\n• have been: sai thì tiếp diễn\n• had been: không cần thiết",
        "tip": "⚡ MẸO 3S: Câu gián tiếp ở quá khứ ('asked us what we _____ doing') → Chọn 'were' ('were doing')!"
    },
    "e5_q37": {
        "topic": "Modal verb khuyên bảo: Should",
        "translation": "Anh ấy bảo chúng tôi rằng chúng tôi phải luôn luôn mang theo la bàn và thiết bị định vị GPS khi đi bộ đường dài ở khu vực này.",
        "why": "Modal verb 'should' dùng để đưa ra lời khuyên thiết yếu: 'should always carry' (nên luôn luôn mang theo).",
        "wrong": "• shouldn't: khuyên không nên mang (ngược nghĩa)\n• ought: thiếu 'to' (phải là ought to)\n• may: có lẽ (không mang tính khuyên răn an toàn)",
        "tip": "⚡ MẸO 3S: Lời khuyên đi rừng cần mang la bàn và GPS ('always carry a compass') → Chọn 'should'!"
    },
    "e5_q38": {
        "topic": "Cấu trúc Recommend + V-ing",
        "translation": "Tôi chắc chắn sẽ không bao giờ khuyên ai đi chệch ra ngoài các con đường mòn đã được đánh dấu.",
        "why": "Cấu trúc: 'recommend + V-ing' (gợi ý/khuyên làm gì) → 'recommend going off'.",
        "wrong": "• go: nguyên mẫu không to\n• to go: chỉ dùng khi có người (recommend sb to V)\n• gone: quá khứ phân từ",
        "tip": "⚡ MẸO 3S: Sau 'recommend' không có tân ngữ người → Chọn ngay 'V-ing' ('going')!"
    },
    "e5_q39": {
        "topic": "Thì tương lai đơn: Will be",
        "translation": "Trong tương lai, tôi chắc chắn sẽ cẩn thận hơn rất nhiều.",
        "why": "Dấu hiệu chỉ thời gian 'In the future' (trong tương lai) diễn tả lời hứa hoặc quyết tâm → Dùng thì tương lai đơn 'will + V' ('will be').",
        "wrong": "• would: quá khứ\n• can: có thể\n• did: trợ động từ quá khứ",
        "tip": "⚡ MẸO 3S: Dấu hiệu vàng 'In the future' (trong tương lai) → Chọn ngay 'will' ('will be')!"
    },
    "e5_q40": {
        "topic": "Cụm tính từ: Fully prepared",
        "translation": "Nếu tôi có đi dã ngoại một lần nữa, tôi sẽ đảm bảo rằng mình đã được chuẩn bị đầy đủ mọi thứ.",
        "why": "Cụm tính từ/phân từ: 'fully prepared' = được chuẩn bị đầy đủ, kỹ càng. Sau to-be 'am fully' cần tính từ/phân từ 'prepared'.",
        "wrong": "• prepare: động từ nguyên mẫu\n• prepares: chia ngôi thứ 3\n• preparing: đang chuẩn bị",
        "tip": "⚡ MẸO 3S: Sau 'am fully' cần tính từ/phân từ → Chọn ngay 'prepared' ('fully prepared')!"
    }
}

# Apply updates to enriched_questions_v2.json
with open(r'g:\AVCD6\enriched_questions_v2.json', 'r', encoding='utf-8') as f:
    questions = json.load(f)

updated_count = 0
for q in questions:
    qId = q.get('id')
    if qId in CLOZE_UPDATES:
        up = CLOZE_UPDATES[qId]
        if not q.get('explanation'):
            q['explanation'] = {}
        q['explanation']['topic'] = up['topic']
        q['explanation']['translation'] = up['translation']
        q['explanation']['why'] = up['why']
        q['explanation']['wrong'] = up['wrong']
        q['explanation']['tip'] = up['tip']
        
        # Also enrich choice_breakdown if choices exist
        opts = q.get('options', {})
        if not q.get('choice_breakdown'):
            q['choice_breakdown'] = {}
        
        # If options are standard, update choice_breakdown with context
        for key in ['A', 'B', 'C', 'D']:
            val = opts.get(key, '')
            if key == q.get('correctAnswer'):
                q['choice_breakdown'][key] = f"phương án ĐÚNG: \"{val}\" (phù hợp hoàn hảo ngữ cảnh và ngữ pháp)"
            else:
                q['choice_breakdown'][key] = f"phương án: \"{val}\" (không phù hợp ngữ cảnh hoặc sai ngữ pháp)"
                
        updated_count += 1

print(f"Successfully updated {updated_count} Cloze questions with high-quality explanations!")

with open(r'g:\AVCD6\enriched_questions_v2.json', 'w', encoding='utf-8') as f:
    json.dump(questions, f, ensure_ascii=False, indent=2)

print("Saved enriched_questions_v2.json successfully.")
