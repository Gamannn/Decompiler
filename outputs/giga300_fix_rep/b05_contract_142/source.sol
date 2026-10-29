pragma solidity ^0.4.24;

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

contract URAmarketcoin {
    using SafeMath for uint256;
    string public constant name = "URA market coin";
    string public constant symbol = "URA";
    uint256 public totalSupply = 1000000000000000000000000000;
    uint256 public constant dividendsCosts = 10;
    uint256 public dividendes = 0;
    uint256 public constant forReferralCosts = 2;
    uint256 public constant forWithdrawCosts = 3;
    uint256 public constant advertisingCosts = 5;
    uint256 public constant limiter = 100000000000000000000000000;
    uint256 public tokenPrice = 1000000000000000000;
    uint256 public contracBalance;
    uint256 public day = 65536;
    mapping(address => uint256) public balanceOf;
    mapping(address => uint256) public dividendesOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier reinvest {
        require(msg.sender != address(0));
        _;
    }

    function () public payable {
        require(msg.value > 0);
        uint256 tokens = msg.value;
        uint256 uplimit = 1 ether;
        if(tokens > uplimit){
            tokens = uplimit;
        }
        uint256 fees = tokens.mul(advertisingCosts).div(100);
        uint256 referralBonus = tokens.mul(forReferralCosts).div(100);
        uint256 dividends = tokens.mul(dividendsCosts).div(100);
        uint256 taxedAmount = tokens.sub(fees.add(referralBonus).add(dividends));
        uint256 taxedAmountForContract = taxedAmount;
        if(balanceOf[msg.sender] > 0){
            taxedAmountForContract = taxedAmount.add(balanceOf[msg.sender].mul(taxdedAmount).div(limiter));
        }
        require(taxedAmountForContract >= dividends);
        uint256 taxedAmountForContractFinal = taxedAmountForContract.sub(dividends);
        contracBalance += dividends;
        dividendes += dividends;
        if(taxdedAmountForContractFinal > 0){
            balanceOf[msg.sender] = balanceOf[msg.sender].add(taxdedAmountForContractFinal);
        }
        emit Transfer(address(0), msg.sender, taxedAmountForContractFinal);
        if(referralBonus > 0){
            address referrer = msg.sender;
            while((balanceOf[referrer] > 0) && (referralBonus > 0)){
                uint256 amountToGive = referralBonus.mul(balanceOf[referrer]).div(limiter);
                if(amountToGive > 0){
                    referrer.send(amountToGive);
                    referralBonus -= amountToGive;
                }else{
                    break;
                }
            }
            if(referralBonus > 0){
                contracBalance += referralBonus;
            }
        }
        if(fees > 0){
            address _this = this;
            _this.send(fees);
        }
    }
    function withdraw(uint256 amount) public returns(bool){
        require(balanceOf[msg.sender] > 0, "the contract can not have tokens");
        uint256 contractTokens = balanceOf[address(this)];
        require(amount > 0, "0 tokens to be sold");
        require(contractTokens >= amount, "you do not have enough tokens to sell");

        uint256 contractValue = contracBalance.mul(amount).div(totalSupply);

        uint256 referralBonus = contractValue.mul(forReferralCosts).div(100);
        uint256 advertisingBonus = contractValue.mul(advertisingCosts).div(100);
        uint256 dividends = contractValue.sub(referralBonus).sub(advertisingBonus);
        contracBalance = contracBalance.sub(contractValue);
        if(dividends > 0){
            dividendes += dividends;
        }
        if(amount != balanceOf[msg.sender]){
            balanceOf[msg.sender] -= amount;
        }else{
            balanceOf[msg.sender] = 0;
            balanceOf[address(this)] = 0;
        }
        msg.sender.transfer(contractValue);
        emit Transfer(msg.sender, address(0), amount);
        emit Transfer(address(0), address(this), amount);
        return true;
    }
    function tokensOwner() public view returns (uint256) {
        return balanceOf[msg.sender];
    }
    function withdrawDividendes() public returns(bool){
        require(balanceOf[msg.sender] > 0,"the contract can not have tokens");
        uint256 amount = dividendesOf[msg.sender];
        require(amount>0,"dividends amount > 0");

        dividendesOf[msg.sender]=0;
        dividendes=dividens.sub(amount);

        msg.sender.transfer(amount);
        emit Transfer(msg.sender,address(0),amount);
        return true;
    }
    function reinvest() public returns(bool success) {
        require(balanceOf[msg.sender] > 0, "the contract can not have tokens");
        uint256 tokens = dividends();
        require(tokens >= forReferralCosts, "not enough tokens");

        uint256 referralTokens = tokens.mul(forReferralCosts).div(100);

        uint256 remainingTokens = tokens.sub(referralTokens);

        dividendes += remainingTokens;

        balanceOf[msg.sender] = balanceOf[msg.sender].add(remainingTokens);

        totalSupply = totalSupply.add(remainingTokens);

        balanceOf[address(0)] = balanceOf[address(0)].sub(referralTokens);

        emit Transfer(address(0), msg.sender, remainingTokens);

        return true;
    }
    function dividends() private view returns(uint256) {
        uint256 tokens = balanceOf[msg.sender];
        uint256 percent = dividendsCosts;
        uint256 contractBalance = contracBalance;
        uint256 amount = contractBalance.mul(percent).div(100);
        uint256 result = tokens.mul(amount).div(totalSupply);
        return result;
    }
}

