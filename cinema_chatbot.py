print("Hello! Welcome to Cinema Chatbot")
while True:
        print("\n" + "="*40)
        print(" WELCOME TO CHAPLIN MEGA SILK WAY (ASTANA) ")
        print("="*40)
        print("Please choose an option:")
        print("1) Cinema schedule")
        print("2) Menu (Cinema Market)")
        print("3) Ticket price")
        print("4) Location")
        print("5) Movie rating")
        print("0) Exit")

        choice = input("\nEnter your choice (0-5): ")

        if choice == '1':
            print("\n CURRENT SCHEDULE (Today):")
            print("- Super Mario: Galactic Movie: 10:20, 14:40, 18:10")
            print("- Scammers: 12:30, 16:50, 21:00")
            print("- Temirlan (Historical Drama): 11:00, 15:30, 20:20")
            print("- The Black Court: 13:10, 19:45, 23:15")
        
        elif choice == '2':
            print("\n MENU & SNACKS:")
            print("- Popcorn (Small/Medium/Large): 1,500 – 3,200 KZT")
            print("- Soft Drinks (0.5L): 1,200 KZT")
            print("- Nachos with cheese: 1,800 KZT")
            print("- Combo Mix (Popcorn + Drink): starts from 2,500 KZT")
        
        elif choice == '3':
            print("\n💳 TICKET PRICES (KZT):")
            print("- Child ticket (3-13 years): 1,500 – 2,200 KZT")
            print("- Student ticket: 1,800 – 3,200 KZT")
            print("- Adult ticket: 2,500 – 4,500 KZT")
            print("- VIP / Luxe Halls: 10,000+ KZT")
            print("*Note: Prices may vary depending on the time (Morning/Evening).")
        
        elif choice == '4':
            print("\n📍 LOCATION:")
            print("Address: 62 Kabanbay Batyr Ave, Astana")
            print("Building: MEGA Silk Way Mall, 2nd Floor")
            
        elif choice == '5':
            print("\ MOVIE RATINGS (Ticketon/IMDb):")
            print("- Super Mario: Galactic Movie: 8.0/10")
            print("- Scammers: 7.8/10")
            print("- Temirlan: 7.5/10")
            print("- The Black Court: 8.2/10")