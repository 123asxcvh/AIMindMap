#!/bin/bash

# 字体下载脚本
echo "🔤 微软雅黑字体下载助手"
echo "================================"

# 创建字体目录
mkdir -p assets/fonts

echo "📁 字体目录已创建: assets/fonts/"
echo ""
echo "请选择获取字体的方式："
echo "1. 从Windows系统复制字体文件"
echo "2. 手动下载字体文件"
echo "3. 使用系统默认字体"
echo ""

read -p "请输入选择 (1-3): " choice

case $choice in
    1)
        echo ""
        echo "📋 请从Windows系统复制以下字体文件："
        echo "   C:\\Windows\\Fonts\\msyh.ttc"
        echo "   C:\\Windows\\Fonts\\msyhbd.ttc"
        echo "   C:\\Windows\\Fonts\\msyhl.ttc"
        echo ""
        echo "复制到当前目录后，请重命名为："
        echo "   MicrosoftYaHei.ttf"
        echo ""
        echo "然后运行以下命令："
        echo "   mv MicrosoftYaHei.ttf assets/fonts/"
        ;;
    2)
        echo ""
        echo "🌐 请从以下合法渠道下载微软雅黑字体："
        echo "   - 微软官方字体包"
        echo "   - 可信的字体下载网站"
        echo ""
        echo "下载后请："
        echo "1. 将字体文件重命名为 MicrosoftYaHei.ttf"
        echo "2. 放置到 assets/fonts/ 目录"
        echo "3. 重新运行转换命令"
        ;;
    3)
        echo ""
        echo "✅ 将使用系统默认字体："
        echo "   - PingFang SC (苹果系统字体)"
        echo "   - Hiragino Sans GB (冬青黑体)"
        echo "   - STHeiti (华文黑体)"
        echo ""
        echo "这些字体对中文支持也很好！"
        ;;
    *)
        echo "❌ 无效选择"
        ;;
esac

echo ""
echo "💡 提示："
echo "   - 字体文件下载后，重新运行转换命令即可"
echo "   - 系统会自动检测并使用可用的字体"
echo "   - 如果遇到问题，请检查字体文件格式和权限"

