#!/bin/bash

# 字体测试脚本
echo "🔤 字体测试工具"
echo "================================"

# 创建测试目录
mkdir -p ../pdf/font_test

echo "📝 正在生成字体测试PDF..."

# 转换测试文档
node dist/bin/mark2pdf.js convert \
  -i "." \
  -o "../pdf/font_test" \
  --verbose

echo ""
echo "✅ 字体测试完成！"
echo "📁 测试PDF已保存到: ../pdf/font_test/"
echo ""
echo "💡 当前使用的字体信息："
echo "   - 系统会自动选择可用的中文字体"
echo "   - 如果安装了微软雅黑，会优先使用"
echo "   - 否则使用系统默认字体（如 Hiragino Sans GB）"
echo ""
echo "🔍 查看测试结果："
echo "   open ../pdf/font_test/test_font.pdf"
