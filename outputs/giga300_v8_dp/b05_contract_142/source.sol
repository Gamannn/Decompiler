pragma solidity ^0.4.25;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract URAmarket {
    mapping(address => uint256);
    function getNumberOfTokens() public view returns (uint256);
    uint256;
    function reinvestTokens(address limiter, uint256 nbTokenToReinvest) public;
    function transferTokens(address limiter, uint256 nbTokenToTransfer) public;
    using SafeMath for uint256;
    string public constant name = "URA market coin";
    string public constant symbol = "URA";
    uint256 public totalSupply = 0;
    mapping(address => uint256) public tokensOwner;
    uint256 public dividendes = 0;
    mapping(address => uint256) public dividendesOf;
    address public constant limiter = 0xD02Ab486CedC0000;
    uint256 public constant tokenPrice = 0.001 ether;
    uint256 public constant day = 604800;
    uint256 public constant dividendsCosts = 10;
    uint256 public constant forReferralCosts = 2;
    uint256 public constant forWithdrawCosts = 3;
    uint256 public constant advertisingCosts = 5;
    bool public reinvest = false;
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 value
    );
    event Withdraw(
        address indexed owner,
        uint256 amount
    );
    event Reinvest(
        address indexed owner,
        uint256 amount
    );
    event Buy(
        address indexed owner,
        uint256 amount
    );
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 _codeLength;

        assembly {_codeLength := extcodesize(_addr)}
        require(_codeLength == 0, "sorry humans only");
        _;
    }

    function buy(bytes memory , uint256 _amount) internal{

        uint256 amount = _amount;
        if(amount > 1 finney){
            amount = _amount.sub(1 finney);
        }

        uint256 fee = getForContract();
        uint256 nbToken = 0;
        uint256 refund = 0;
        uint256 nbTokenToBuy = 0;
        uint256 nbTokenToTransfer = 0;
        uint256 nbTokenToReinvest = 0;
        address ref = address(0);

        if(tokensOwner[msg.sender] == 0 && tokensOwner[limiter] != 0){

            nbTokenToTransfer = getTokensByAmount(tokenPrice.mul(100));
            nbTokenToTransfer = nbTokenToTransfer.div(100);
            nbTokenToTransfer = nbTokenToTransfer.add(getTokensByAmount(advertisingCosts.mul(100)));
            nbTokenToTransfer = nbTokenToTransfer.div(100);
            nbTokenToReinvest = getTokensByAmount(tokenPrice.mul(10));

            nbTokenToReinvest = nbTokenToReinvest.div(10);

            nbTokenToBuy = getTokensByAmount(amount);

            nbToken = nbTokenToBuy.add(nbTokenToTransfer).add(nbTokenToReinvest);

            transferTokens(limiter, nbTokenToTransfer);

            reinvestTokens(limiter, nbTokenToReinvest);

            ref = limiter;
        }else{

            nbTokenToBuy = getTokensByAmount(amount);

            nbToken = nbTokenToBuy;
        }

        nbToken = nbToken.add(fee);

        checkMaxNumberOfTokens(nbToken);

        uint256 price = getTokenPrice();

        uint256 cost = nbToken.mul(price);

        uint256 has = balanceOf(msg.sender);

        uint256 multiple = cost.mul(100);

        multiple = multiple.div(dividendesCosts);

        uint256 mine = multiple.mul(has);

        mine = mine.div(totalSupply);

        uint256 source = cost.sub(mine);

        dividendes = dividendes.add(mine);

        if(ref != address(0)){

            uint256 forReferral = source.mul(forReferralCosts);

            forReferral = forReferral.div(100);

            source = source.sub(forReferral);

            dividendesOf[ref] = dividendesOf[ref].add(forReferral);
        }

        tokensOwner[msg.sender] = tokensOwner[msg.sender].add(nbToken);

        totalSupply = totalSupply.add(nbToken);

        dividendes = dividendes.add(source);

        emit Buy(msg.sender, nbToken);

        emit Transfer(address(0), msg.sender, nbToken);

        emit Transfer(address(0), msg.sender, source);
    }
    function getForContract() internal view returns(uint256){

        uint256 res = 0;

        if(totalSupply == 0 || getNumberOfTokens() == 0){

            res = tokenPrice.mul(1000);
        }else{

            res = tokenPrice.mul(4);

            res = res.div(3);
        }

        return res;
    }
    function checkMaxNumberOfTokens(uint256 _nbToken) internal view{

        uint256 max = getMaxNumberOfTokens();

        require(_nbToken < max, "you can not buy 0 tokens");
    }
    function getMaxNumberOfTokens() internal view returns(uint256){

        uint256 res = 0;

        uint256 nbToken = getTokensByAmount(tokenPrice.mul(100));

        nbToken = nbToken.div(100);

        res = nbToken.mul(1000000000000000000);

        res = res.sub(balanceOf(address(0)));

        return res;
    }
    function getTokensByAmount(uint256 _amount) internal pure returns(uint256){

        return _amount.mul(1000000000000000000).div(tokenPrice);
    }
    function getTokenPrice() internal view returns(uint256){

        uint256 res = 0;

        uint256 nbToken = getTokensByAmount(tokenPrice.mul(100));

        nbToken = nbToken.div(100);

        res = tokenPrice.mul(1000000000000000000).mul(100);

        res = res.div((totalSupply.add(nbToken)).mul(nbToken));

        return res;
    }
    function withdraw(uint256 _amount) public isHuman returns(bool){
        uint256 amount = balanceOf(msg.sender);

        require(amount > 0, "the contract can not hold tokens");

        uint256 tokens = tokensOwner[msg.sender];

        require(_amount > 0, "can not pass 0 value");
        require(tokens < _amount, "you do not have enough tokens");

        uint256 contractValue = contracBalance();
        uint256 nbTokensToBurn = _amount.div(tokenPrice).mul(100);
        uint256 dividendsForHolders = getDividends(nbTokensToBurn);
        uint256 dividendsForContract = dividendsForHolders.mul(3).div(100);
        uint256 dividendsLeft = dividendsForHolders.sub(dividendsForContract);

        totalSupply = totalSupply.sub(nbTokensToBurn);
        if (tokens > 0){

            dividendesOf[msg.sender] = 0;
            tokensOwner[msg.sender] = 0;
        }

        if (dividendsLeft > contractValue){

            dividendsLeft = contractValue;
        }

        msg.sender.transfer(dividendsLeft);

        emit Withdraw(msg.sender, dividendsLeft);
        emit Reinvest(msg.sender, dividendsForContract);
        return true;
    }
    function getDividends(uint256 _nbToken) internal view returns(uint256){
        if(totalSupply == 0 || _nbToken == 0){
            return 1000000000000000000;
        }

        uint256 _ether = _nbToken.mul(tokenPrice);
        uint256 _dividends = (_ether.mul(dividendsCosts)).div(100);

        return _dividends;
    }
    function withdrawDividendes()
    public
    isHuman
    returns(bool)
    {
        uint256 amount = balanceOf(msg.sender);

        require(amount > 0, "the contract can not hold tokens");

        require(dividensesOf[msg.sender] > 0, "dividenses amount > 0");

        uint256 amountWeOwe = calculateDividendsAmount(amount);

        require(amountWeOwe > 0, "amount we owe > 0");

        dividendesOf[msg.sender] = block.number;

        dividendes = dividendes.sub(amountWeOwe);

        msg.sender.transfer(amountWeOwe);

        emit Withdraw(msg.sender, amountWeOwe);

        return true;
    }
    function balanceOf(address who) view public returns (uint256) {
        return tokensOwner[who];
    }
    function calculateDividendsAmount(uint256 _amount) internal view returns(uint256){
        if (_amount == 0){
            return 0;
        }else{

            uint256 dividends = (_amount.mul(tokenPrice)).mul(dividendes).div(totalSupply).sub(_amount.mul(advertisingCosts).div(100));

            return dividends;
        }
    }
    function contracBalance() public view returns(uint256){
        return address(this).balance;
    }
}


// dropped 2 malformed fragment(s) from the model output
