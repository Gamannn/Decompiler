pragma solidity ^0.4.24;

contract FastnFurious {
    mapping (address => uint) public participation;
    Deposit[] public getDeposit;
    uint public constant MIN_DEPOSIT = 1 ether / 100 * 100;
    uint public constant MAX_DEPOSIT = 1 ether / 100 * 10000;
    uint public constant START_MULTIPLIER = 125;
    uint public constant PROMO_PERCENT = 6;
    uint public constant TECH_PERCENT = 2;
    uint public currentReceiverIndex;
    struct Deposit {
        address depositer;
        address referrer;
        uint depositAmount;
        uint multiplier;
        uint date;
    }
    event DepositEvent(
        address indexed depositer,
        address indexed referrer,
        uint amount,
        uint date
    );
    event WithdrawalEvent(
        address indexed withdrawer,
        uint amount,
        uint date
    );

    function percentRate(address _depositar) public view returns (uint) {
        uint rate = START_MULTIPLIER + (participation[_depositar] * 5);
        if (rate > 150) {
            rate = 150;
        }
        return rate;
    }
    function getDeposits(address _investorAddress) public view returns (
        uint[] memory depositsAmounts,
        address[] memory referrers,
        uint[] memory dates
    ) {
        uint count = getDepositsCount(_investorAddress);
        if(count > 0){
            depositsAmounts = new uint[](count);
            referrers = new address[](count);
            dates = new uint[](count);

            uint pos = 0;
            for(uint i = 0; i < getDeposit.length; i++){
                if(getDeposit[i].depositer == _investorAddress){
                    depositsAmounts[pos] = getDeposit[i].depositAmount;
                    referrers[pos] = getDeposit[i].referrer;
                    dates[pos] = getDeposit[i].date;
                    pos++;
                }
            }
        } else {
            depositsAmounts = new uint[](0);
            referrers = new address[](0);
            dates = new uint[](0);
        }
    }
    function getQueueLength() public view returns (uint) {
        return getDeposit.length - currentReceiverIndex;
    }
    function getDepositsCount(address _investor) public view returns (uint) {
        uint count;
        for (uint i = currentReceiverIndex; i < getDeposit.length; i++) {
            if (getDeposit[i].depositer == _investor) {
                count++;
            }
        }
        return count;
    }
    function () external payable {

        require(gasleft() >= 500000, "We require gas!");

        require(msg.value >= MIN_DEPOSIT && msg.value <= MAX_DEPOSIT);

        uint promoPercent = PROMO_PERCENT;
        uint techPercent = TECH_PERCENT;

        uint rate = percentRate(msg.sender);
        if(rate > 150){
            rate = 150;
        }

        Deposit memory newDeposit = Deposit({
            depositer: msg.sender,
            referrer: msg.referrer == address(0) ? address(0) : msg.referrer,
            depositAmount: msg.value,
            multiplier: START_MULTIPLIER + rate,
            date: now
        });

        getDeposit.push(newDeposit);

        participation[msg.sender]++;

        uint promoReward = msg.value * PROMO_PERCENT / 100;
        address(0x0A4DB4F62314Db6539B60F0E1CBe2377B918953BD).transfer(promoReward);

        uint techReward = msg.value * TECH_PERCENT / 100;
        address(0x93D552BDe4D55D2e32DEDA3a04D3B2CeA2B5595).transfer(techReward);

        payOut();
    }
    function payOut() private {
        uint balance = this.balance;
        uint i = 0;
        while(i < getDeposit.length) {
            uint totalPay = 0;
            uint j = currentReceiverIndex + i;
            if(j < getDeposit.length) {
                totalPay = getDeposit[j].depositAmount * getDeposit[j].multiplier - getDeposit[j].date;
                if(totalPay >= getDeposit[j].depositAmount) {
                    address(getDeposit[j].depositer).transfer(getDeposit[j].depositAmount);
                    delete getDeposit[j];
                } else {
                    address(getDeposit[j].depositer).transfer(totalPay);
                    getDeposit[j].depositAmount -= totalPay;
                    getDeposit[j].date = totalPay;
                }
            }
            balance -= totalPay;
            i++;
            if(gasleft() <= 500000) break;
        }
        currentReceiverIndex += i;
    }
}

