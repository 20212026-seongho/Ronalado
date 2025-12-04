#Stock Valuelation

#===========Traditional invsetment=================
def PERvalue():
    print("현재 per를 통해 회사의 가치평가에 대해 파악합니다. ")
    try:
        per = float(input("per에 대해 입력하세요: "))
        psr = float(input("psr에 대해 입력하세요 "))
    except ValueError:
        print("오류!!! 숫자를 입력하세요.")
        return
    if(per <= 15):
         print("PER: 적정가격입니다. ")
    elif per > 200:
         print("PER: 고평가 되어있습니다. ")
    elif 15 < per <= 200:
        if(per > psr * 3):
            print("PSR대비 PER이 고평가되어있습니다. ")
        elif per < per * 3:
            print("PSR대비 PER이 적정가격입니다. ")


def ROEvalue():
    print("ROE를 통해 회사의 수익성을 파악합니다.")
    try:
        a = float(input("당기 순이익: "))
        b = float(input("자기자본: "))
        ROE = (a / b) * 100
    except ValueError:
        print("오류!! 숫자만 입력해주세요.")
    except ZeroDivisionError:
        print("오류!! 자기자본에 0을 넣지 말아주세요.")
        return
    if(ROE >= 10):
        print("수익성이 좋으니, 미래전망이 좋습니다.")
    elif 0 <= ROE < 10:
        print("수익성이 좋지 않습니다. ")
    elif ROE < 0:
        print("그 회사는 적자이다. ")
        
#corporatebond = 회사부채
def corporatebond():
    print("회사부채에 대해 파악합니다.")
    answer = input("혹시 회사가 부채를 가지고 있나요? (네 / 아니요): ")
    if answer == "네":
        try:
            a = float(input("2025년 1분기 부채를 적어주세요: "))
            b = float(input("2025년 2분기 부채를 적어주세요: "))
            c = float(input("2025년 3분기 부채를 적어주세요: "))
            d = float(input("2025년 4분기 부채를 적어주세요: "))
        except ValueError:
            print("오류!! 숫자만 입력만 해주세요")
            return
        if(a < b < c < d):
            print("부채가 증가하고 있으니 주의해야 합니다.")
        else: 
            print("지켜볼만한 회사입니다. ")
    elif answer == "아니요":
        print("부채가 없습니다. 제정이 좋습니다.")

#cashvalue = 잉여현금
def cashvalue():
    print("잉여현금흐름을 파악합니다.")
    answer = input("잉여 현금의 흐름이 어떤가요? (good / bad): ")
    if answer == "good":
        print("성장가능성이 높습니다.")
    elif answer == "bad":
        print("회사의 현상황이 좋지 않아 보입니다.")

#==============Future Valuation==============================
#미래지향가치
def future_Valuation():
    print("미래 성장성 및 독점 평가에 대해 파악힙니다.")
    try:
        per = float(input("현재 PER을 입력하세요: "))
        eps_growth = float(input("향후 3년 평균 EPS 예상 성장률 (%)을 입력하세요: "))
        
        
        gross_profit = float(input("매출 총이익을 입력하세요: "))
        sales = float(input("매출액을 입력하세요: "))
        
        rd_investment = float(input("연구개발(R&D) 투자액을 입력하세요: "))
    except ValueError:
        print("오류!! 숫자만 입력해주세요.")
        return 
   
    print("\n[평가 1: PEG Ratio (성장성)]")
    if eps_growth > 0:
        PEG = per / eps_growth
        print(f" PEG Ratio: {PEG:} ")
        if PEG <= 1:
            print("PEG: 성장성 대비 매우 저평가되어 있습니다.")
        elif PEG > 2:
            print("PEG: 성장성 대비 고평가되어 있을 수 있습니다.")
    else:
        print("EPS 성장률이 0 이하입니다. 사지 마십시오!!.")
        

    print("\n[평가 2: 매출 총이익률 (독점력)]")
    if sales > 0:
        GM = (gross_profit / sales) * 100
        print(f"매출 총이익률 (Gross Margin): {GM:}%")
        if GM >= 40: 
            print("GM: 40% 이상. 높은 마진율은 독점적 지위나 강력한 경쟁 우위를 시사합니다.")
        elif GM < 20:
            print("GM: 마진율이 낮습니다. 경쟁이 치열하거나 비용 통제가 어렵습니다.")
    
    print("\n[평가 3: R&D 투자 비중 (미래 재투자)]")
    if sales > 0:
        RDRatio = (rd_investment / sales) * 100
        print(f"매출액 대비 R&D 투자 비중: {RDRatio:}%")
        if RDRatio >= 5: 
            print("R&D: 5% 이상. 미래 성장을 위한 투자가 활발합니다.")
        else:
            print("R&D: 투자 비중이 낮습니다. 미래 성장이 둔화될 수 있습니다.")

def Traditinal_investment():
    print("======Traditional Investment======")
    PERvalue()
    ROEvalue()
    corporatebond()
    cashvalue()
    print("============ 분석완료 =============")

def Future_investment():
    print("========Future Investment========")
    future_Valuation()
    print("============ 분석완료 ============")

def choice_investment():
    while True:
        print("\n투자 성향을 선택해주세요:")
        print("1. 미래지향적 가치투자")
        print("2. 전통적 가치투자")
        choice = input("선택 (1 또는 2): ")
        
        if choice == '1':
            Future_investment()
            break
        elif choice == '2':
            Traditinal_investment()
            break
        else:
            print("잘못된 입력입니다. 1 또는 2를 입력해주세요.")

choice_investment()