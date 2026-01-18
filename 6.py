word = input("Введите слово для проверки: ")
    char_list = list(word)
    print(f"   list('{word}') = {char_list}")

    print(f"   Исходный список: {char_list}")
    print(f"   Перевернутый список: {reversed_list}")

    # 3. Сравниваем два списка
    print("\n3️⃣  Сравниваем списки:")

    # Подробное сравнение символов
    print("   Поэлементное сравнение:")
    all_match = True

    for i in range(len(char_list)):
        if i < len(reversed_list):
            if char_list[i] == reversed_list[i]:
                print(f"     Символ {i + 1}: '{char_list[i]}' == '{reversed_list[i]}' ✓")
            else:
                print(f"     Символ {i + 1}: '{char_list[i]}' != '{reversed_list[i]}' ✗")
                all_match = False

    # 4. Вывод результата
    print("\n" + "=" * 50)
    print("📊 РЕЗУЛЬТАТ ПРОВЕРКИ:")
    print("=" * 50)

    if char_list == reversed_list:
        print(f"\n🎉 Слово '{word}' - ПАЛИНДРОМ!")
        print("   Читается одинаково слева направо и справа налево")
    else:
        print(f"\n❌ Слово '{word}' - НЕ ПАЛИНДРОМ")
        print("   Не читается одинаково в обе стороны")

    # Дополнительная информация
    print("\n" + "-" * 50)
    print("💡 ИНТЕРЕСНЫЕ ФАКТЫ:")

    # Примеры палиндромов
    palindromes = ["ан