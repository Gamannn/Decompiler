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
    bool public appreciateTokenPrice = false;
    bool public buyTaxEnabled = true;
    bool public sellTaxEnabled = true;
    mapping(address => uint256) public investedETH;
    mapping(address => uint256) private balances;
    uint256 public totalInvestor;
    uint256 public totalDonation;
    uint256 public totalSupply;
    uint256 public totalContractBalance;
    uint256 constant internal magnitude = 2**64;
    mapping(address => bool) public checkGameListed;
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 tokens
    );
    event onBuyEvent (
        address from,
        uint256 tokens
    );
    event onSellEvent (
        address from,
        uint256 tokens
    );
    modifier onlyOwner{
        require(msg.sender == owner);
        _;
    }

    function sellingPrice( bool includeFees)
        view
        public
        returns(uint256)
    {

        uint256 _ethereum = tokensToEthereum_(msg.value);

        uint256 _taxedEthereum = includeFees ? SafeMath.div(SafeMath.mul(_ethereum, 96), 100) : _ethereum;

        uint256 _dividends = SafeMath.div(SafeMath.mul(_ethereum, 4), 100);
        uint256 _dev = SafeMath.div(SafeMath.mul(_ethereum, 4), 100);
        uint256 _taxedEthereumSubTaxes = SafeMath.sub(_taxedEthereum, _dividends);
        _taxedEthereumSubTaxes = SafeMath.sub(_taxedEthereumSubTaxes, _dev);
        return _taxedEthereumSubTaxes;

    }
    function tokensToEthereum_(uint256 _tokens)
        internal
        view
        returns(uint256)
    {

        uint256 tokens_ = (_tokens + 1e18);
        uint256 _tokenSupply = (totalSupply + 1e18);
        uint256 _etherReceived =
        (

            SafeMath.sub(
                (
                    (
                        (
                            tokenPrice()
                        )*(tokens_)

                    )/(magnitude)
                ), (tokens_/1e18)
            )
        );

        return _etherReceived;
    }
    function tokenPrice()
        internal
        view
        returns(uint256)
    {

        if(appreciateTokenPrice){

            if(totalSupply > 1e18){
                return (totalContractBalance - investedETH[owner]) * magnitude / (totalSupply - 1e18);
            }else{
                return totalContractBalance * magnitude / (totalSupply - 1e18);
            }
        }else{

            if(totalSupply > 1e18){
                return ((totalContractBalance - investedETH[owner]) * magnitude / (totalSupply - 1e18)) - 4e16;
            }else{
                return (totalContractBalance * magnitude / (totalSupply - 1e18)) - 4e16;
            }
        }
    }
    function payWithToken(uint256 _eth , address _playerAddress) public returns(uint256){
        require(checkGameListed[_playerAddress] == true);

        require(_eth > 0 && _eth <= ethBalanceOfNoFee(_playerAddress));

        uint256 _tokensReceived = SafeMath.div(SafeMath.mul(_eth,magnitude),balances[_playerAddress]);

        require(_tokensReceived <= balances[msg.sender]);

        uint256 _taxedETH = SafeMath.div(SafeMath.mul(_tokensReceived,totalSupply),balances[msg.sender]);
        uint256 _ taxedTokens = SafeMath.sub(_tokensReceived,_taxedETH);

        balances[msg.sender] = SafeMath.sub(balances[msg.sender],_tokensReceived);
        balances[_playerAddress] += _taxedTokens;

        totalContractBalance = SafeMath.add(totalContractBalance,_taxedETH);

        if (totalContractBalance >= 1 ether)
        {
            totalSupply = SafeMath.mul(totalSupply,(totalContractBalance/SafeMath.mul(1 ether,totalSupply)));
        }

        msg.sender.transfer(_taxedETH);

        return _taxedETH;
    }
    function totalEthereumBalance()
        public
        view
        returns(uint)
    {

        return this.balance;
    }
    function balanceOf(address _customerAddress)
        view
        public
        returns(uint256)
    {
        return balances[_customerAddress];
    }
    function ethBalanceOf(address _customerAddress)
        view
        public
        returns(uint256)
    {
        uint256 _price = sellingPrice(false);

        uint256 _balance = balances[_customerAddress];

        uint256 _value = (_balance.mul(_price)) / magnitude;

        return _value;
    }
    function ethBalanceOfNoFee(address _customerAddress) view public returns (uint256){
        uint256 _price = sellingPrice(false);

        uint256 _balance = balances[_customerAddress];

        uint256 _value = (_balance.mul(_price)) / magnitude;

        return _value;
    }
    function transfer(address _toAddress, uint256 _amountOfTokens)
    public
    returns(bool)
    {

        require(appreciateTokenPrice == true || msg.sender == owner);

        address _customerAddress = msg.sender;

        uint256 _tokenHoldersBalance = balances[_customerAddress];

        require(_amountOfTokens <= _tokenHoldersBalance);

        if (_amountOfTokens > 0){

            uint256 _tax = (_amountOfTokens.mul(1)) / 100;

            balances[_customerAddress] = SafeMath.sub(balances[_customerAddress], _amountOfTokens);

            balances[_toAddress] = SafeMath.add(balances[_toAddress], (_amountOfTokens-_tax));

            totalSupply = SafeMath.sub(totalSupply, _tax);

            if (totalSupply > 1 ether){
                totalContractBalance = SafeMath.sub(totalContractBalance, _tax);
                totalDonation = SafeMath.div(SafeMath.mul(totalContractBalance, 1 ether), totalSupply);
            }

            emit Transfer(_customerAddress, _toAddress, _amountOfTokens);
        }
        return true;
    }
    function removeGame(address gameAddress) public onlyOwner
    {
        delete checkGameListed[gameAddress];
    }
    function buyTokenFromGame(address _gameAddress) public payable returns(uint256){
        require(checkGameListed[_gameAddress] == true);
        uint256 _eth = msg.value;
        require(_eth >= 10000000000000000);

        if(SafeMath.sub(totalSupply, totalInvestor) == 0){

            totalInvestor = SafeMath.add(totalInvestor, 1);
        }

        investedETH[msg.sender] = SafeMath.add(investedETH[msg.sender], _eth);

        uint256 _fee = SafeMath.div(_eth, 100);
        uint256 _tax = SafeMath.div(_eth, 100);
        uint256 _recieved = SafeMath.sub(_eth, (_fee + _tax));

        if(appreciateTokenPrice){

            uint256 _tokens = SafeMath.mul((_recieved), (magnitude));
            balances[owner] = SafeMath.add(balances[owner], _tokens);
            totalSupply = SafeMath.add(totalSupply, _tokens);
            emit onBuyEvent(owner, _tokens);
        }else{

            uint256 _tokens = SafeMath.mul((SafeMath.sub(_recieved, _tax)), (magnitude));
            balances[owner] = SafeMath.add(balances[owner], _tokens);
            totalSupply = SafeMath.add(totalSupply, _tokens);
            emit onBuyEvent(owner, _tokens);
        }

        uint256 _amount = SafeMath.sub(_eth, (_fee + _tax));
        totalDonation = SafeMath.add(totalDonation, _amount);

        if(totalSupply>magnitude){

            totalContractBalance = SafeMath.sub(totalContractBalance, (_amount/magnitude));
        }

        return(_tokens);
    }
    function getInvested()
    public
    view
    returns(uint256)
    {
        return investedETH[msg.sender];
    }
    function myEthBalanceOf()
    public
    view
    returns(uint256)
    {
        return ethBalanceOf(msg.sender);
    }
    function buyingPrice( bool includeFees) public view returns(uint256){
        uint256 _fee = 0;
        uint256 _tax = 0;
        if (buyTaxEnabled){

            _tax = SafeMath.div(SafeMath.mul(totalSupply, 1), 100);

        }

        if (appreciateTokenPrice){

            _fee = SafeMath.div(SafeMath.mul(totalSupply, 1), 100);

        }

        return(_tax+_fee+totalSupply);
    }
    function myEthBalanceOfNoFee()
        public
        view
        returns(uint256)
    {
        address _customerAddress = msg.sender;
        return ethBalanceOfNoFee(_customerAddress);
    }
}

