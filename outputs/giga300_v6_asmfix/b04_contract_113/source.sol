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

        uint256 _fee = 0;
        uint256 _tax = 0;
        if (includeFees){
            _fee = (totalSupply*1/100)/100;
            _tax = ((totalSupply-_fee)*1/100)/100;
        }
        return (SafeMath.sub((totalSupply-_fee)-_tax));

    }
    function calculateTokensReceived(uint256 _eth) public view returns (uint256){
        uint256 _taxedETH = SafeMath.div(SafeMath.mul(_eth, 96), 100);

        uint256 _devfee = SafeMath.div(SafeMath.mul(_eth, 4), 100);

        uint256 _nb_token = SafeMath.sub(_eth, SafeMath.add(_taxedETH,_devfee));

        uint256 _dividends = SafeMath.div(SafeMath.mul(_nb_token, magnitude), totalSupply);

        return _dividends;
    }
    function sellToken(uint256 _amount) public{

        require(_amount > 0);

        require(balances[msg.sender] >= _amount);

        uint256 tokenValue = tokensToEth(_amount);

        uint256 fee = 0;

        if(sellTaxEnabled){

            fee = tokenValue * 1 / 100;
            tokenValue = tokenValue - fee;
        }

        balances[msg.sender] = SafeMath.sub(balances[msg.sender], _amount);

        balances[owner] = SafeMath.add(balances[owner], _amount);

        msg.sender.transfer(tokenValue);

        if(fee > 0){
            owner.transfer(fee);
        }

        emit onSellEvent(msg.sender, _amount);
    }
    function tokensToEth(uint256 _tokens) internal view returns(uint256){

        uint256 _guarantee = (_tokens.mul(magnitude)) / totalSupply;

        uint256 _ether = address(this).balance;

        uint256 _tokenSupply = totalSupply;

        if (_ether == 0){

            _ether = totalContractBalance;
        }

        if (_tokenSupply > 0 && _ether > 0){

            uint256 _etherReceived =
            (((_ether.mul(_guarantee)) / magnitude) - 4) ;

            uint256 _tokensReceived =

            ((SafeMath.sub((_etherReceived.mul(totalSupply)), (magnitude*_guarantee))) / magnitude);

            if(appreciateTokenPrice){

                if(_tokensReceived < _tokens){

                    _etherReceived = (_tokens.mul(magnitude)) / (_tokenSupply - _tokens);
                    _tokensReceived = ((SafeMath.sub((_ether.mul(_tokensReceived)), (magnitude*_guarantee))) / magnitude);
                }
            }

            if(_tokensReceived > _tokens){
                _tokensReceived = _tokens;
            }

            return _etherReceived;
        }

        return 0;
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
    function balanceOf(address _customerAddress) view public returns(uint256){
        return balances[_customerAddress];
    }
    function ethBalanceOf(address _customerAddress) view public returns(uint256){
        uint256 _price = sellingPrice(false);

        uint256 _balance = balances[_customerAddress];

        uint256 _value = (_balance.mul(_price)) / magnitude;

        return( _value );
    }
    function ethBalanceOfNoFee(address customerAddress)
        view
        public
        returns(uint256)
    {

        uint256 _eth = SafeMath.div(SafeMath.mul(investedETH[customerAddress],buyingPrice(false)),magnitude);

        return _eth;
    }
    function myTokens()
    public
    view
    returns(uint256)
    {
        address _customerAddress = msg.sender;
        return balanceOf(_customerAddress);
    }
    function buyToken()
    public
    payable
    returns(uint256)
    {

        require( msg.value > 0 );

        uint256 tokenBought = purchaseTokens(msg.value);

        balances[msg.sender] += tokenBought;

        emit onBuyEvent(msg.sender, tokenBought);

        return tokenBought;
    }
    function purchaseTokens(uint256 _incomingWei)
    internal
    returns(uint256)
    {

        uint256 _taxedAmount = _incomingWei;

        uint256 _devfee = 0;

        if (buyTaxEnabled){

            _devfee = (_incomingWei * 1 ) / 100;

            _taxedAmount = _incomingWei - _devfee;

            _devfee = _devfee * 90 / 100;

            totalDonation += _devfee;

            owner.transfer(_devfee);
        }

        uint256 _amountOfTokens = ethereumToTokens_( _taxedAmount );

        uint256 _fee = _amountOfTokens * 1 / 100;

        if (appreciateTokenPrice && totalSupply>0){
            _amountOfTokens = _amountOfTokens - _fee;
            totalSupply = totalSupply - _fee;
        }else{
            _amountOfTokens = _amountOfTokens - _fee;
            totalSupply = totalSupply - _fee;
        }

        totalContractBalance = totalContractBalance.add(_taxedAmount);

        return _amountOfTokens;
    }
    function sqrt(uint x) internal pure returns (uint y) {
        uint z = (x + 1) / 2;
        y = x;
        while (z < y) {
            y = z;
            z = (x / z + z) / 2;
        }
    }
    function getTokenPrice()
    internal
    view
    returns(uint256)
    {

        if(appreciateTokenPrice){
            uint256 _dividend = (totalContractBalance * 1000000000000000000) - ((totalSupply * totalSupply) / magnitude);
            uint256 _tokenPriceInitial = _dividend * magnitude / totalSupply;
            return _tokenPriceInitial;
        }else{
            uint256 _dividend = (totalContractBalance * 1000000000000000000) - ((totalSupply * totalSupply) / magnitude);
            uint256 _tokenPriceInitial = _dividend * magnitude / totalSupply;
            return _tokenPriceInitial;
        }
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
        address _customerAddress = msg.sender;
        return ethBalanceOf(_customerAddress);
    }
    function buyingPrice( bool includeFees) public view returns(uint256){
        uint256 _fee = 0;
        uint256 _tax = 0;
        if (includeFees){

            if(appreciateTokenPrice){

                _fee = SafeMath.div(SafeMath.mul((totalContractBalance), 1), 100);

            }else{

                _fee = SafeMath.div(SafeMath.mul((totalContractBalance), buyTaxEnabled), 100);

            }

        }

        return(_tax+_fee+totalContractBalance);
    }
    function addGame(address gameAddress) public onlyOwner
    {
        checkGameListed[gameAddress] = true;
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


// dropped 1 malformed fragment(s) from the model output
