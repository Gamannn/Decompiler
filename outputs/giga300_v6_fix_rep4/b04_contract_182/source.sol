pragma solidity ^0.4.18;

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

interface ContractReceiver {
    function tokenFallback(address _from, uint256 _value, bytes _data) external;
}

contract Vitalik2X {
    uint256 public ERC20Basic;
    using SafeMath for uint256;
    string public constant name = "Vitalik2X";
    string public constant symbol = "V2X";
    uint256 public constant decimals = 18;
    uint256 public totalSupply = 10**24;
    uint256 public constant multiplier = 10**decimals;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    address public owner;
    uint256 public creationBlock;
    uint256 public mainPotTokenBalance;
    uint256 public mainPotETHBalance;
    mapping(address => bool) public accountLocked;
    mapping(address => uint256) public blockLockOf;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event TokenPurchase(address indexed purchaser, uint256 value, uint256 amount);
    event TokenSell(address indexed seller, uint256 value, uint256 amount);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    event DonatedETHToMainPot(address indexed donor, uint256 value);

    function approve(address spender, uint256 value) public returns (bool success) {
        require(spender != address(0));
        require(value == 0 || allowance[msg.sender][spender] == 0);

        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(block.number >= blockLockOf[_from], "Address is still locked.");
        require(_from != address(0));
        require(_to != address(0));
        require(_to != address(this));

        balanceOf[_to] = balanceOf[_to].add(_value);
        balanceOf[_from] = balanceOf[_from].sub(_value);

        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);

        emit Transfer(_from, _to, _value);
        return true;
    }
    function tokenSliceAmount(uint256 tokensBought) public view returns (uint256) {
        uint256 ethToSend = tokensBought.mul(mainPotETHBalance).div(totalSupply);
        uint256 newTotalSupply = totalSupply.add(tokensBought);
        uint256 newEthBalance = mainPotETHBalance.sub(ethToSend);

        return newEthBalance.sub(newEthBalance.mul(tokensBought).div(newTotalSupply));
    }
    function tokenSlicePercentage(uint256 _value) public view returns (uint256) {
        return _tokenSlicePercentage(_value);
    }
    function _tokenSlicePercentage(uint256 _value) internal view returns (uint256) {
        return _value.mul(mainPotTokenBalance).div(totalSupply.add(mainPotTokenBalance)).mul(100).div(totalSupply.sub(mainPotTokenBalance));
    }
    function buyTokensFromPot()
    public
    payable
    returns (uint256)
    {
        require(msg.value > 0, "msg.value is a big value than cap.");
        uint256 tokensBought = ethSliceAmount(msg.value);

        require(mainPotETHBalance >= ethSliceCap(), "Pot does not have enough tokens to buy.");

        mainPotETHBalance = mainPotETHBalance.sub(tokensBought.mul(ethSlicePercentage(msg.value)).div(multiplier));
        mainPotTokenBalance = mainPotTokenBalance.sub(tokensBought);

        balanceOf[this] = balanceOf[this].add(tokensBought);
        balanceOf[msg.sender] = balanceOf[msg.sender].add(tokensBought);

        emit Transfer(this, msg.sender, tokensBought);
        emit TokenPurchase(msg.sender, msg.value, tokensBought);

        return tokensBought;
    }
    function withdrawToken(address tokenAddress) external onlyOwner {
        require(tokenAddress != address(this));
        ERC20Basic token = ERC20Basic(tokenAddress);
        uint256 amount = token.balanceOf(this);
        token.transfer(owner, amount);
    }
    function sellTokensToPot(uint256 _value) public returns(bool success){
        uint256 ethValue = ethSliceAmount(_value);

        require(ethValue <= ethSliceCap());

        require(_transfer(this, msg.sender, _value));

        mainPotTokenBalance = mainPotTokenBalance.sub(_value);

        mainPotETHBalance = mainPotETHBalance.add(ethValue);

        msg.sender.transfer(ethValue);

        emit TokenSell(msg.sender, ethValue, _value);

        return true;
    }
    function _transfer(address _from, address _to, uint256 _value) internal returns (bool success) {
        balanceOf[_from] = balanceOf[_from].add(_value);
        balanceOf[_to] = balanceOf[_to].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function donateTokensToMainPot(uint256 _amount) public returns(bool success){
        require(_transfer(this, _amount));
        mainPotTokenBalance = mainPotTokenBalance.add(_amount);
        TokenSell(msg.sender, _amount);
        return true;
    }
    function _transfer(address _from, uint256 _value) internal returns (bool success) {
        require(balanceOf[_from] >= _value);
        balanceOf[msg.sender] = balanceOf[msg.sender].add(_value);
        balanceOf[_from] = balanceOf[_from].sub(_value);
        Transfer(_from, msg.sender, _value);
        return true;
    }
    function donateETHToMainPot() payable public returns(bool success){
        require(msg.value > 0);

        mainPotETHBalance = mainPotETHBalance.add(msg.value);
        emit DonatedETHToMainPot(msg.sender, msg.value);
        return true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(block.number >= blockLockOf[msg.sender], "Address is still locked.");
        address sender = msg.sender;
        if (_to == address(this)) {
            return super.transfer(_to, _value);
        } else {
            return super.transferInternal(sender, _to, _value);
        }
    }
    function transferInternal(address _from, address _to, uint256 _value) internal returns (bool success) {
        require(balanceOf[_from] >= _value, "Owner does not have enough tokens.");

        uint256 lockTime = (creationBlock - mainPotTokenBalance) / 5;
        if (lockTime > 1350) {
            lockTime = 1350;
        }
        blockLockOf[_to] = block.number + lockTime;
        if (blockLockOf[_to] < block.number + 59000) {
            blockLockOf[_to] = block.number + 59000;
        }

        totalSupply = totalSupply.add(_value);
        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);

        emit Transfer(0, _to, _value);
        return true;
    }
    function ethSliceCap() public view returns (uint256) {
        return mainPotETHBalance.mul(30).div(100);
    }
    function tokenSliceCap() public view returns (uint256) {
        return mainPotETHBalance.mul(100).div(100);
    }
    function transfer(address _to, uint256 _value, bytes _data) public returns (bool success) {
        require(_to != address(this));
        require(super.transfer(_to, _value));

        if (_to.isContract()) {
            ContractReceiver receiver = ContractReceiver(_to);
            receiver.tokenFallback(msg.sender, _value, _data);
        }

        return true;
    }
    function isContract(address _addr) private view returns (bool is_contract) {
        uint length;
        assembly {

            length := extcodesize(_addr)
        }
        return (length > 0);
    }
    function ethSliceAmount(uint256 tokensBought) public view returns (uint256) {
        return mainPotETHBalance.mul(tokensBought).div(mainPotTokenBalance.sub(tokensBought)).sub(tokensBought.mul(ethSlicePercentage(tokensBought)).div(100));
    }
    function withdrawETH() external onlyOwner {
        owner.transfer(this.balance.sub(mainPotETHBalance));
    }
    function ethSlicePercentage(uint256 tokensBought) public view returns (uint256) {
        return ethSliceAmount(tokensBought).div(100);
    }
}

