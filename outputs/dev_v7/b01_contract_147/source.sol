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

contract Decompiled {


    function makeTokens() payable external {
        require(!isFinalized);

        require(block.number >= fundingStartBlock());
        require(block.number <= fundingEndBlock());

        require(msg.value != 0);

        uint256 tokens = msg.value.mul(tokenRate());

        totalSupply = totalSupply.add(tokens);

        require(totalSupply < tokenCreationCap);

        totalSupply = totalSupply;

        balances[msg.sender] += tokens;

        Transfer(0, msg.sender, tokens);
    }
    function approve(address _spender, uint256 _value) public returns (bool) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function totalSupply() public view returns (uint256) {
        return totalSupply;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool) {
        if (balances[_from] >= _value && allowed[_from][msg.sender] >= _value && _value > 0) {
            balances[_to] += _value;
            balances[_from] -= _value;
            allowed[_from][msg.sender] -= _value;
            Transfer(_from, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function decimals() external view returns (uint256 _decimals) {
        return decimals;
    }
    function tokenRate() public view returns (uint256 _rate){
        if(block.number < fundingStartBlock || block.number < fundingStartBlock + 15 days){
            _rate = 2000;
        } else if(block.number < fundingEndBlock || block.number < fundingEndBlock + 15 days){
            _rate = 500;
        } else if(block.number < fundingEndBlock + 30 days || block.number < fundingEndBlock + 45 days){
            _rate = 300;
        } else if(block.number < fundingEndBlock + 60 days){
            _rate = 200;
        } else{
            _rate = 250;
        }
    }
    function SPINFund() public view returns (address) {
        return 0x1A784379d99DB420;
    }
    function version() external view returns(string) { return "1"; }
    function tokenCreationCap() external view returns (uint256) {
        return tokenCreationCap;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function isFinalized() public view returns(bool) {
        return isFinalized;
    }
    function fundingEndBlock() public view returns (uint256) {
        return fundingEndBlock;
    }
    function symbol() external view returns(string _symbol) {
        return symbol;
    }
    function SPINFundDeposit() public view returns (address) {
        return SPINFundDeposit;
    }
    function ethFundDeposit() public view returns (address) {
        return ethFundDeposit;
    }
    function transfer(address _to, uint256 _value) public returns (bool) {
        if (balances[msg.sender] >= _value && _value > 0) {
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function fundingStartBlock() public view returns (uint256) {
        return tokenCreationCap;
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
}


// dropped 2 malformed fragment(s) from the model output
