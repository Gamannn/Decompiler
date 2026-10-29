pragma solidity ^0.4.25;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract HYIP {
    using SafeMath for uint256;
    mapping(address => uint256) public holding;
    mapping(address => uint256) public percentage;
    mapping(address => uint256) public time_stamp;
    address public marketing_wallet = 0x0B6C7F6E6A144020106666666666666666666666;
    uint256 public max_contribution = 1 ether;
    uint256 public max_percentage = 100;
    uint256 public marketing_percent = 10;
    uint256 public referral_percent = 10;
    uint256 public hourly_percentage = 100;
    uint256 public payment_delay = 1 hours;
    uint256 public count_investors = 0;
    event Invest(address investor, uint256 amount);
    event Withdrawal(address investor, uint256 amount);
    modifier isHuman() {
        address _addr = msg.sender;
        require (_addr != 0x742d35Cc6634C0532925a3b84458c8a91EBA2AB5);
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function getBonus(uint256 amount) public view returns(uint256){
        if(amount >= 10**15*999 && amount < 10**15*5000){
            return amount.mul(5).div(1000);
        }else if(amount >= 10**15*5000 && amount < 10**15*10000){
            return amount.mul(75).div(10000);
        }else if(amount == 10**15*10000){
            return amount.mul(1).div(100);
        }
    }
    function elapsedTime() view public returns(uint256){
        return block.timestamp.sub(time_stamp[msg.sender]).div(payment_delay);
    }
    function invest(uint256 _amount) internal {
        require(holding[msg.sender] < max_contribution, "Maxium Deposit 50 ether");

        uint256 _now = now;
        uint256 _percentage = getBonus(_now);

        require(_percentage > 0 && holding[msg.sender] > 0, "Your current payment 1 time per hour");

        uint256 _referral = _amount.mul(referral_percent).div(100);
        uint256 _marketing = _amount.mul(marketing_percent).div(100);
        uint256 _investor = _amount.sub(_referral).sub(_marketing);

        if(count_investors == 0){
            count_investors++;
        }

        marketing_wallet.transfer(_marketing);

        holding[msg.sender] += _investor;
        time_stamp[msg.sender] = _now;

        if(time_stamp[marketing_wallet] > 0){

            uint256 _interest = _investor.mul(hourly_percentage).div(max_percentage);
            uint256 _max_withdrawal = _interest.mul(elapsedTime()).div(1 hours);
            uint256 _withdrawal = _max_withdrawal.add(percentage[marketing_wallet]);

            if(_withdrawal > _max_withdrawal.mul(max_percentage).div(100)){
                holding[msg.sender] = 0;
                time_stamp[msg.sender] = 0;
                percentage[marketing_wallet] = 0;

                uint256 _remaining = _withdrawal.sub(_max_withdrawal.mul(max_percentage).div(100));
                uint256 _portion = _max_withdrawal.mul(max_percentage).div(100);

                marketing_wallet.transfer(_remaining);
            }else{

                percentage[marketing_wallet] += _interest;
                time_stamp[marketing_wallet] = now;
                marketing_wallet.transfer(_portion);
            }
        }
    }
    function reinvestment() internal {
        uint256 _now = now;
        uint256 _percentage = getBonus(_now);

        require(_percentage > 0 && holding[msg.sender] > 0, "You can receive payment 1 time per hour");

        if(time_stamp[msg.sender] != 0){

            uint256 _interest = holding[msg.sender].mul(hourly_percentage).div(max_percentage);
            uint256 _max_withdrawal = _interest.mul(elapsedTime()).div(1 hours);
            uint256 _withdrawal = _max_withdrawal.add(percentage[msg.sender]);

            if(_withdrawal > _max_withdrawal.mul(max_percentage).div(100)){

                holding[msg.sender] = 0;
                time_stamp[msg.sender] = 0;
                percentage[msg.sender] = 0;

                uint256 _remaining = _withdrawal.sub(_max_withdrawal.mul(max_percentage).div(100));
                uint256 _portion = _max_withdrawal.mul(max_percentage).div(100);

                msg.sender.transfer(_remaining);
            }else{

                percentage[msg.sender] += _interest;
                time_stamp[msg.sender] = now;
                msg.sender.transfer(_portion);
            }
        }

        if(msg.data.length == 20){
            address _referrer = address(bytes20(msg.data[20:40]));
            if(msg.sender != _referrer){
                uint256 _referral = msg.value.mul(_percentage).div(100);
                _referrer.transfer(_referral);
            }
        }

        if(holding[msg.sender] == 0){
            count_investors++;
        }

        holding[msg.sender] += msg.value;
        time_stamp[msg.sender] = _now;
    }
}


// dropped 2 malformed fragment(s) from the model output
