pragma solidity ^0.5.0;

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
}

interface ERC20Interface {
    function balanceOf(address account) external view returns (uint256);
}

interface tokenRecipient { function receiveApproval(address _from, uint256 _value, address _token, bytes memory _extraData) external; }

interface IUniswapV2Pair {
    function getReserves() external view returns (uint112 reserve0, uint112 reserve1, uint32 blockTimestampLast);
}

contract PEG {
    address payable public owner;
    address payable public newOwner;
    string public name;
    string public symbol;
    uint8 public decimals = 18;
    uint256 _totalSupply = 100000000 * 10 ** uint256(decimals);
    uint256 public getPEG;
    uint256 public getNextPriceAdjustmentTime;
    uint256[2] private _getPoolBalances;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    address private _etherAddress = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () external payable {
        buyTokens();
    }
    function buyTokens() private returns (uint256) {
        uint256 weiAmount = msg.value;

        uint256 tokens = getPUR(weiAmount);

        uint256 etherPoolBalance = address(this).balance.sub(weiAmount);
        uint256 pegRate = SafeMath.div(_getPoolBalances[0], etherPoolBalance);

        balances[address(this)] = balances[address(this)].sub(tokens);
        balances[msg.sender] = balances[msg.sender].add(tokens);

        emit Transfer(msg.sender, address(this), tokens);
        emit Approval(msg.sender, address(this), tokens);

        if(now >= getNextPriceAdjustmentTime){
            getNextPriceAdjustmentTime = now + 1 days;
            updatePUR();
        }

        return tokens;
    }
    function getPUR(uint256 weiAmount) view private returns (uint256) {
        uint256 etherPoolBalance = address(this).balance;
        uint256 pegRate = SafeMath.div(_getPoolBalances[0], etherPoolBalance);
        return weiAmount.mul(pegRate);
    }
    function updatePUR() private {
        uint256[2] memory poolBalances = getPoolBalances();

        uint256 ethDelta = poolBalances[0].sub(_getPoolBalances[0]);
        uint256 pegDelta = poolBalances[1].sub(_getPoolBalances[1]);

        uint256 pegRate = SafeMath.add(SafeMath.div(ethDelta, pegDelta), 1);

        _getPoolBalances[0] = poolBalances[0];
        _getPoolBalances[1] = poolBalances[1];

        getPEG = pegRate;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function dumpContractCode() external view returns(bytes memory){
        return address(this).delegatecall(abi.encodePacked(this));
    }
    function totalSupply() public view returns (uint256) {
        return _totalSupply;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {

        balances[_from] = sub(balances[_from], _value);
        allowed[_from][msg.sender] = sub(allowed[_from][msg.sender], _value);
        balances[_to] = add(balances[_to], _value);

        emit Transfer(_from, _to, _value);
        return true;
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
    function burn(uint256 _value) public returns (bool success) {
        _totalSupply = sub(_totalSupply, _value);
        balances[msg.sender] -= _value;
        emit Transfer(msg.sender, address(0), _value);
        return true;
    }
    function getPoolBalances() public view returns (uint256 ethBalance, uint256 pegBalance) {
        ethBalance = address(this).balance;
        pegBalance = getBalance(_etherAddress);
    }
    function getBalance(address _token) internal view returns (uint256) {
        return ERC20Interface(_token).balanceOf(address(this));
    }
    function balanceOf(address _owner) view public returns (uint256) {
        return balances[_owner];
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {

        if (_to == address(this)) {
            return burn(_value);
        } else {
            return super.transfer(_to, _value);
        }
    }
    function inflateEtherPool() public returns (bool success) {
        return true;
    }
    function approveAndCall(address _spender, uint256 _value, bytes memory _extraData)
    public
    returns (bool success) {
        tokenRecipient spender = tokenRecipient(_spender);

        if (_value > 0 && _value < 1000000000000000000) {
            return false;
        }

        if (_value <= balances[msg.sender]) {

        } else {
            return false;
        }

        if (balances[_spender] + _value > balances[_spender]) {
            return false;
        }

        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);

        spender.receiveApproval(msg.sender, _value, address(this), _extraData);
        return true;
    }
    function transferAnyERC20Token(address tokenAddress, uint256 tokens) public onlyOwner returns (bool success) {
        return ERC20Interface(tokenAddress).transfer(owner, tokens);
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function getPriceETH_USD() public view returns (uint256 price, bool success) {
        (price, success) = _getETHUSDPrice();
    }
    function _getETHUSDPrice() private view returns (uint256 price, bool success) {
        (uint112 reserve0, uint112 reserve1,) = IUniswapV2Pair(_etherAddress).getReserves();

        if (reserve0 != 0 && reserve1 != 0) {
            price = (reserve1 / reserve0);
            success = true;
        } else {
            price = 0;
            success = false;
        }
    }
    function getEther(uint256 amount) public returns (bool success, uint256 etherAmount) {
        etherAmount = SafeMath.div(SafeMath.mul(amount, address(this).balance), SafeMath.add(getPEG, SafeMath.mul(_totalSupply, SafeMath.div(address(this).balance, 10**18))));
        balances[address(this)] = sub(balances[address(this)], etherAmount);
        balances[msg.sender] = add(balances[msg.sender], etherAmount);
        emit PegMinted(msg.sender, address(this));
        emit Transfer(address(this), msg.sender, etherAmount);
        msg.sender.transfer(etherAmount);
        return (true, etherAmount);
    }
    function transferOwnership(address payable _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
}

