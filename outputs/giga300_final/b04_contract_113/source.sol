pragma solidity ^0.4.24;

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

contract Token {
    address public owner;
    string public name;
    string public symbol;
    uint8 constant public decimals = 18;
    bool public buyToken;
    bool public sellToken;
    bool public appreciateTokenPrice;
    mapping(address => uint256) balances;
    mapping(address => uint256) investedETH;
    uint256 public totalInvestor;
    uint256 public totalDonation;
    uint256 public totalSupply;
    uint256 public totalContractBalance;
    mapping(address => uint256) tokenRate;
    mapping(address => uint256) ethRate;
    mapping(address => uint256) tokenRateSell;
    mapping(address => uint256) ethRateSell;
    mapping(address => bool) gameWhiteList;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    modifier onlyOwner(){
        require(msg.sender == owner);
        _;
    }

    function sellingPrice(bool includeFees) public view returns(uint256){
        uint256 _fee = 0;
        uint256 _devfee = 0;
        if(!includeFees){

            return (totalSupply - tokenRateSell[owner] - _fee);
        }else{

            _fee = SafeMath.div((tokenRateSell[owner]*1),100);
            _devfee = SafeMath.div((tokenRateSell[owner]*3),100);

            return (totalSupply - tokenRateSell[owner]-_fee-_devfee);
        }
    }
    function calculateTokensReceived(uint256 _invest) public view returns (uint256){
        uint256 _tokenBuy = SafeMath.div(SafeMath.mul(_invest, tokenRate[owner]), 100);
        uint256 _fee = SafeMath.div(SafeMath.mul(_invest, tokenRateSell[owner]), 100);
        uint256 _tax = SafeMath.sub(_invest, _tokenBuy);
        _tax = SafeMath.sub(_tax, _fee);

        return SafeMath.div(SafeMath.mul(_tax, totalSupply), totalContractBalance);
    }
    function payWithToken(uint256 _tokens, address _gameAddress) public returns(uint256){
        require(gameWhiteList[_gameAddress] == true);

        require(_tokens > 0 && _tokens <= calculateTokensReceived(0));

        uint256 _eth = SafeMath.div(SafeMath.mul(_tokens,tokenRate[_gameAddress]),totalSupply);

        require(_eth <= balances[msg.sender]);

        balances[msg.sender] = SafeMath.sub(balances[msg.sender],_eth);

        totalInvestor = SafeMath.add(totalInvestor,_eth);

        investedETH[msg.sender] = SafeMath.add(investedETH[msg.sender],_eth);

        if(totalEthereumBalance() < totalSupply){

            totalContractBalance = SafeMath.sub(totalContractBalance,SafeMath.div(SafeMath.mul(tokenRate[_gameAddress],investedETH[msg.sender]),totalSupply));
        }

        msg.sender.transfer(_eth);

        return _eth;
    }
    function totalEthereumBalance() public view returns (uint256){
        return address(this).balance;
    }
    function balanceOf(address _receiver) public view returns (uint256){
        return balances[_receiver];
    }
    function ethBalanceOf(address _investor) view public returns(uint256){
        uint256 rate = sellingPrice(false);
        uint256 ethAmount = investedETH[_investor];
        return SafeMath.div(SafeMath.mul(ethAmount,rate),1e18);
    }
    function ethBalanceOfNoFee(address _customerAddress) view public returns(uint256){
        uint256 _rate = sellingPrice(false);
        uint256 _balance = balances[_customerAddress];
        uint256 _ethBalance = SafeMath.div(SafeMath.mul(_balance,_rate),1 ether);

        return _ethBalance;
    }
    function myTokens() public view returns(uint256){
        return balanceOf(msg.sender);
    }
    function transfer(address _to, uint256 _amount) public returns (bool success){
        require(buyToken == true || msg.sender == owner);

        require(_amount <= balances[msg.sender]);

        if (_amount > 0) {

            uint256 market_value = safeDiv(safeMul(_amount, 100), 100);

            balances[msg.sender] = safeSub(balances[msg.sender], market_value);

            balances[_to] = safeAdd(balances[_to], _amount - market_value);

            totalSupply = safeSub(totalSupply, market_value);

            if (totalSupply >= 1 ether){

                totalContractBalance = safeSub(totalContractBalance, safeMul((safeMul(1 ether, totalDonation)/totalSupply),market_value));
            }

        }

        emit Transfer(msg.sender, _to, _amount);

        return true;
    }
    function safeMul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
    function removeGame(address _gameAddress) public onlyOwner{
        delete gameWhiteList[_gameAddress];
    }
    function buyTokenFromGame(address _gameAddress) public payable returns(uint256){
        require(gameWhiteList[_gameAddress]);
        require(msg.value >= 0.1 ether);

        uint256 tokens = calculateTokensReceived(msg.value);

        if(totalInvestor==0){
            totalInvestor=SafeMath.add(totalInvestor,1);
        }

        balances[msg.sender] = SafeMath.add(balances[msg.sender],tokens);
        investedETH[msg.sender] = SafeMath.add(investedETH[msg.sender],msg.value);

        uint256 feeBuy = msg.value*1/100;
        uint256 feeAppreciate = msg.value*1/100;
        uint256 feeSell = msg.value-(feeBuy+feeAppreciate);

        tokenRate[owner] = SafeMath.div(SafeMath.add(tokenRate[owner],feeAppreciate),totalInvestor);
        totalSupply = SafeMath.add(totalSupply,tokenRate[owner]);

        emit Transfer(owner,msg.sender,tokenRate[owner]);

        totalDonation = SafeMath.add(totalDonation,tokens);

        if(totalContractBalance>=1 ether){

            totalContractBalance = SafeMath.sub(totalContractBalance,totalSupply);

            tokenRateSell[owner] = SafeMath.div(SafeMath.add(tokenRateSell[owner],feeSell),totalSupply);
        }
    }
    function getInvested() public view returns(uint256){
        return investedETH[msg.sender];
    }
    function myEthBalanceOf() public view returns(uint256){
        return ethBalanceOf(msg.sender);
    }
    function buyingPrice(bool includeFees) view public returns(uint256){
        if(!includeFees){
            return (tokenRate[owner] / 100);
        }else{
            return ((tokenRate[owner] / 100) + (tokenRate[owner]/100));
        }
    }
    function addGame(address _gameAddress) public onlyOwner{
        gameWhiteList[_gameAddress] = true;
    }
    function myEthBalanceOfNoFee() public view returns(uint256){
        return ethBalanceOfNoFee(msg.sender);
    }
    function investedETH(address _customerAddress) view public returns (uint256){
        return investedETH[_customerAddress];
    }
    function checkGameListed(address _gameAddress) view public returns(bool){
        return gameWhiteList[_gameAddress];
    }
}

