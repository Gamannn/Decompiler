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

contract URAmarket {
    event ForAdvertising(address _forAdvertising);
    function balanceOf(address _owner) external view returns (uint256 balance);
    using SafeMath for uint256;
    string constant public name = "URA market coin";
    string constant public symbol = "URA";
    uint256 constant public decimals = 18;
    uint256 public totalSupply = 0;
    mapping(address => uint256) public tokensOwner;
    uint256 public dividendes = 0;
    mapping(address => uint256) public dividendesOf;
    address constant private _owner = 0x0000000000000000000000000000000000000000;
    uint256 constant public tokenPrice = 0.001 ether;
    uint256 constant public limiter = 1000000000000000000000000000;
    uint256 constant public day = 604800;
    uint256 constant public dividendsCosts = 10;
    uint256 constant public forReferralCosts = 2;
    uint256 constant public forWithdrawCosts = 3;
    uint256 constant public advertisingCosts = 5;
    bool public reinvest = true;
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 value
    );
    event DividendsPaid (
        address indexed user,
        uint256 amount
    );
    event Withdraw (
        address indexed user,
        uint256 amount
    );
    event Reinvest (
        address indexed user,
        uint256 amount
    );
    modifier onlyTokenHolders () {
        require(balanceOf(msg.sender) > 0);
        _;
    }

    function () external payable {
        require(!isContract(msg.sender), "the contract can not hold tokens");
        buyTokens(msg.data, msg.value);
    }
    function isContract(address account) private view returns (bool) {

        uint256 size;

        assembly { size := extcodesize(account) }
        return size > 0;
    }
    function buyTokens(bytes memory referralCode, uint256 weiAmount) private {

        require(weiAmount <= 1000000000000000000000000000, "the amount must be less than 1000000000000000000000000000");

        uint256 faucet = getFaucet();

        uint256 tokens = weiAmount.div(tokenPrice);

        uint256 dividends = weiAmount.mul(dividendsCosts).div(100);

        uint256 forReferral = weiAmount.mul(forReferralCosts).div(100);

        uint256 forAdvertising = weiAmount.mul(advertisingCosts).div(100);

        uint256 forOwner = weiAmount.sub(tokens.add(dividends).add(forReferral).add(forAdvertising));

        require(faucet.add(tokens) >= faucet, "internal error");
        require(tokensOfOwner(msg.sender).add(tokens) != 0, "you can not buy 0 tokens");

        tokens = tokens.add(dividends);

        tokens = tokens.add(forReferral);

        require(tokensOfOwner(referrerAddress(referralCode)).add(tokens) >= tokensOfOwner(referrerAddress(referralCode)), "internal error");

        dividendes += forAdvertising;

        tokensOwner[msg.sender] = tokensOwner[msg.sender].add(tokens);

        totalSupply = totalSupply.add(tokens);

        tokensOwner[address(this)] = tokensOwner[address(this)].add(forOwner);

        emit Transfer(address(0), msg.sender, tokens);
        emit Transfer(address(0), address(0), tokens);
        emit Transfer(address(0), address(this), forOwner);
    }
    function getFaucet() private view returns (uint256) {
        uint256 result = 0;

        if (totalSupply == 0 || getNumberofTokensSold() == 0) {
            result = 150000000000000000000000000;
        } else {
            result = totalSupply.mul(getNumberofTokensSold()).div(totalSupply);
        }

        return result;
    }
    function referrerAddress(bytes memory referralCode) private pure returns (address) {
        return address(bytes20(referralCode));
    }
    function tokensOfOwner(address _owner) private view returns (uint256) {
        return tokensOwner[_owner];
    }
    function getNumberofTokensSold() private view returns (uint256) {
        return totalSupply.sub(tokensOwner[address(this)]);
    }
    function withdraw (uint256 _amount) public onlyTokenHolders returns(bool){
        uint256 amount = _amount;
        uint256 tokens = balanceOf(msg.sender);

        require(amount > 0 , 'cannot pass 0 value');
        require(tokens >= amount , 'you do not have enough tokens');

        uint256 _dividendes = dividends();

        uint256 _forWithdraw = _amount.mul(_dividendes).div(contracBalance());

        uint256 _forReferral = _forWithdraw.mul(forWithdrawCosts).div(100);

        uint256 _forAdvertising = _forWithdraw.mul(advertisingCosts).div(100);

        totalSupply = totalSupply.sub(amount);

        if (_forReferral > 0){

            dividendes = dividendes.add(_forReferral);
            dividendes = dividendes.add(_forAdvertising);

            emit DividendsPaid(msg.sender, _forReferral);
            emit ForAdvertising(_forAdvertising);
        }

        if (tokens == amount){

            tokensOwner[msg.sender] = 0;
            dividendesOf[msg.sender] = 0;
        }else{

            dividendesOf[msg.sender] = dividendesOf[msg.sender].sub(block.number);
            tokensOwner[msg.sender] = tokensOwner[msg.sender].sub(amount);
        }

        msg.sender.transfer(_forWithdraw.add(_forAdvertising));

        emit Withdraw(msg.sender, _forWithdraw.add(_forAdvertising));
        emit ForAdvertising(_forAdvertising);

        return true;
    }
    function dividends() private view returns(uint256){
        return contracBalance().mul(dividendsCosts).div(100);
    }
    function contracBalance() private view returns(uint256){
        return address(this).balance;
    }
    function withdrawDividendes()
    public
    onlyTokenHolders
    returns(bool)
    {
        uint256 _dividends = dividendesOf[msg.sender];
        require(_dividends > 0, 'cannot pass 0 value');
        require(dividendesOf[msg.sender] > 0, '""');

        uint256 _amount = calculateAmount(_dividends);

        require(_amount > 0, 'dividends amount > 0');

        dividendesOf[msg.sender] = block.number;
        dividendes = dividendes.sub(_amount);
        msg.sender.transfer(_amount);

        emit DividendsPaid(msg.sender, _amount);
        return true;
    }
    function calculateAmount(uint256 _value)
    internal
    view
    returns(uint256)
    {

        if (_value == 0) {
            return 0;
        }

        uint256 _amount = _value.mul(tokenPrice).mul(100 - dividendsCosts).div(limiter).mul(100).div(100);
        return _amount;
    }
    function balanceOf(address _owner) external view returns (uint256 balance) {
        return tokensOwner[_owner];
    }
}

