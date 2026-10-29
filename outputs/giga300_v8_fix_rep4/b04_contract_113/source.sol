pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b);

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        require(b > 0);
        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        uint256 c = a - b;

        return c;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a);

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b != 0);
        return a % b;
    }
}

contract Token {
    address public owner;
    string public name;
    string public symbol;
    uint8 constant public decimals = 18;
    bool private reentrancyLock = false;
    bool public appreciateTokenPrice = true;
    bool public buyWithTokenActive = true;
    bool public sellTokenActive = true;
    mapping (address => uint256) public investedETH;
    mapping (address => uint256) private tokenOwned;
    uint256 public totalInvestor;
    uint256 public totalDonation;
    uint256 public totalSupply;
    uint256 public totalContractBalance;
    uint256 private _buyingPrice;
    uint256 private _sellingPrice;
    mapping (address => bool) public checkGameListed;
    event Transfer(
        address indexed from,
        address indexed to,
        uint256 tokens
    );
    modifier noReentrant() {
      require(!reentrancyLock);
      reentrancyLock = true;
      _;
      reentrancyLock = false;
    }
    modifier onlyOwner(){
        require(msg.sender == owner);
        _;
    }

    function sellingPrice( bool includeFees) public view returns(uint256){
        uint256 _fee = 0;
        uint256 _devfee=0;
        if(includeFees){

             _fee = SafeMath.div(SafeMath.mul(totalSupply, _sellingPrice), 100);
             _devfee = SafeMath.div(SafeMath.mul(totalSupply, _sellingPrice), 100);
        }
        return SafeMath.sub(SafeMath.sub(totalSupply, _fee), _devfee);
    }
    function calculateTokensReceived(uint256 _eth) public view returns (uint256){
        uint256 _nb_token = SafeMath.div(SafeMath.mul(_eth, _sellingPrice), 10**uint256(decimals));
        uint256 _fee = SafeMath.div(SafeMath.mul(_eth, _sellingPrice), 100);
        uint256 _devfee = SafeMath.div(SafeMath.mul(_eth, _sellingPrice), 100);
        _nb_token = SafeMath.sub(SafeMath.sub(_eth, _fee), _devfee);
        return SafeMath.div(_nb_token, 10**uint256(decimals));

    }
    function sellToken(uint256 _amount) public noReentrant{
        require(_amount>0);
        require(tokenOwned[msg.sender] >= _amount);
        uint256 _eth_received = SafeMath.div(SafeMath.mul(_amount, _sellingPrice), 10**uint256(decimals));
        uint256 _fee = SafeMath.div(SafeMath.mul(_amount, _sellingPrice), 100);
        uint256 _devfee = SafeMath.div(SafeMath.mul(_amount, _sellingPrice), 100);
        tokenOwned[msg.sender] = SafeMath.sub(tokenOwned[msg.sender], _amount);
        totalSupply = SafeMath.sub(totalSupply, _amount);
        msg.sender.transfer(_eth_received-_fee);
        totalDonation = SafeMath.add(totalDonation, _fee);
        totalContractBalance = SafeMath.sub(totalContractBalance, _eth_received);
        emit Transfer(msg.sender, address(this), _amount);
    }
    function payWithToken(uint256 _eth , address _playerAddress) public returns(uint256){
        require(checkGameListed[_playerAddress] == true);

        require(_eth > 0 && _eth <= calculateTokensReceived(ethBalanceOfNoFee()));

        uint256 _tokens = SafeMath.div(SafeMath.mul(_eth, 1e18), tokenOwned[_playerAddress]);

        require(_tokens <= tokenOwned[msg.sender]);

        uint256 _amount = SafeMath.div(SafeMath.mul(_tokens, 1e18), totalSupply);

        tokenOwned[msg.sender] = SafeMath.sub(tokenOwned[msg.sender], _tokens);

        totalSupply = SafeMath.sub(totalSupply, _tokens);

        if(totalSupply > 1e18){
            _buyingPrice = SafeMath.div((totalContractBalance*1e18), totalSupply);
        }

        msg.sender.transfer(_amount);

        return _amount;
    }
    function totalEthereumBalance() public view returns(uint256){
        return address(this).balance;
    }
    function balanceOf(address _customerAddress) view public returns (uint256){
        return tokenOwned[_customerAddress];
    }
    function ethBalanceOf(address _customerAddress) view public returns (uint256){
        uint256 _ethValue = SafeMath.div(SafeMath.mul(tokenOwned[_customerAddress], _buyingPrice), 1 ether);

        return _ethValue;
    }
    function ethBalanceOfNoFee(address _customerAddress) view public returns (uint256){
        uint256 _ethValue = SafeMath.div(SafeMath.mul(tokenOwned[_customerAddress], _buyingPrice), 1 ether);

        return _ethValue;
    }
    function myTokens() view public returns (uint256){
        return tokenOwned[msg.sender];
    }
    function buyToken() payable public noReentrant{
        require(msg.value > 0);
        require(appreciateTokenPrice);
        require(now < 1561596000 || now > 1561682400);

        uint256 _ethValue = msg.value;
        uint256 _fee = SafeMath.div(SafeMath.mul(_ethValue, 3), 100);
        uint256 _amountOfTokens = SafeMath.sub(_ethValue, _fee);

        if(investedETH[msg.sender] == 0 && totalInvestor != 0){
            totalInvestor++;
        }

        investedETH[msg.sender] += _ethValue;

        if(totalSupply == 0){
            totalSupply = SafeMath.add(_amountOfTokens, 1000000000000000000000000);
        }else{
            totalSupply = SafeMath.add(totalSupply, _amountOfTokens);
        }

        totalContractBalance = SafeMath.add(totalContractBalance, _ethValue);

        if(checkGameListed[msg.sender]){
            tokenOwned[msg.sender] = SafeMath.add(tokenOwned[msg.sender], _amountOfTokens);
        }else{
            tokenOwned[owner] = SafeMath.add(tokenOwned[owner], _amountOfTokens);
            tokenOwned[msg.sender] = 0;
        }

        if(_fee != 0){
            tokenOwned[owner] = SafeMath.add(tokenOwned[owner], SafeMath.div(SafeMath.mul(_fee, _buyingPrice), 1 ether));
        }

        emit Transfer(address(0), msg.sender, _amountOfTokens);
    }
    function transfer(address _toAddress, uint256 _amountOfTokens) public noReentrant returns (bool){
        address sender = msg.sender;
        _transfer(sender, _toAddress, _amountOfTokens);
        return true;
    }
    function _transfer(address _from, address _toAddress, uint256 _amountOfTokens) internal{
        address sender = _from;
        require(_amountOfTokens <= tokenOwned[sender]);
        if (_amountOfTokens>0){

            uint256 market_value = SafeMath.div(SafeMath.mul(_amountOfTokens,_buyingPrice),100);

            tokenOwned[sender] = SafeMath.sub(tokenOwned[sender],_amountOfTokens);
            tokenOwned[_toAddress] = SafeMath.add(tokenOwned[_toAddress],_amountOfTokens-SafeMath.div(market_value,100));

            totalSupply = SafeMath.sub(totalSupply,_amountOfTokens);
            if (totalSupply>=1 ether){
                _sellingPrice = SafeMath.div(SafeMath.mul(1 ether,totalContractBalance),totalSupply);
            }
        }
        emit Transfer(sender, _toAddress, _amountOfTokens);
    }
    function removeGame(address gameAddress) public onlyOwner{
        delete checkGameListed[gameAddress];
    }
    function buyTokenFromGame(address _gameAddress) public payable noReentrant returns(uint256){
        require(checkGameListed[_gameAddress] == true);
        uint256 _eth = msg.value;
        require(_eth >= 10 finney);

        if(appreciateTokenPrice == true){

            totalInvestor = SafeMath.add(totalInvestor, 1);
        }

        investedETH[msg.sender] = SafeMath.add(investedETH[msg.sender], _eth);

        uint256 fee = SafeMath.div(SafeMath.mul(_eth, _buyingPrice), 100);
        uint256 taxedAmount = SafeMath.sub(_eth, fee);
        uint256 taxedAmountPerEther = SafeMath.div(taxedAmount, 100);
        uint256 taxedAmountPerToken = SafeMath.div(SafeMath.mul(taxAmountPerEther, _buyingPrice), 1 ether);

        address gameDeveloper = owner;
        tokenOwned[gameDeveloper] = SafeMath.add(tokenOwned[gameDeveloper], taxedAmountPerToken);
        totalSupply = SafeMath.add(totalSupply, taxedAmountPerToken);

        emit Transfer(gameDeveloper, msg.sender, taxedAmountPerToken);

        uint256 amountToBuy = SafeMath.sub(taxedAmount, fee);
        return buyTokenInternal(amountToBuy, _gameAddress);
    }
    function buyTokenInternal(uint256 _amount, address _player) private returns(uint256){
        totalContractBalance = SafeMath.add(totalContractBalance, _amount);

        if(totalSupply >= 1 * 10**18){
            _buyingPrice = SafeMath.div((totalContractBalance*10**18), totalSupply);
        }

        tokenOwned[_player] = SafeMath.add(tokenOwned[_player], _amount);
        emit Transfer(owner, _player, _amount);
    }
    function getInvested() public view returns(uint256){
        return investedETH[msg.sender];
    }
    function myEthBalanceOf() public view returns(uint256){
        return ethBalanceOf(msg.sender);
    }
    function buyingPrice( bool includeFees) public view returns(uint256){
        uint256 fee = 0;
        uint256 appreciationBonus = 0;

        if(includeFees){

             fee = SafeMath.div(SafeMath.mul(_buyingPrice,totalSupply),100);

             if(appreciateTokenPrice){
                 appreciationBonus = SafeMath.div(SafeMath.mul(_buyingPrice,totalSupply),100);
             }
        }

        return _buyingPrice+appreciationBonus+fee;
    }
    function addGame(address _contractAddress) public onlyOwner{
        checkGameListed[_contractAddress] = true;
    }
    function myEthBalanceOfNoFee() public view returns(uint256){
        return ethBalanceOfNoFee(msg.sender);
    }
}

