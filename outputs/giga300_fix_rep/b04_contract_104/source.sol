pragma solidity ^0.4.18;

contract HON {
    string public constant symbol = "HON";
    string public constant name = "HON";
    uint8 public constant decimals = 18;
    uint256 public totalSupply = 0;
    uint256 public fundingStartBlock;
    uint256 public blackFridayEndBlock;
    uint256 public fundingEndBlock;
    bool public funding = false;
    bool public refundstate = false;
    bool public migratestate = false;
    address public hon1ninja;
    address public hon2backup;
    address public migrationMaster;
    uint256 public constant tokenCreationRate = 1000;
    uint256 public constant tokenCreationCap = 1000000000 * tokenCreationRate;
    uint256 public constant token18KstepCAP = 18000000 * tokenCreationRate;
    uint256 public constant tokenXstepCAP = 20000000 * tokenCreationRate;
    uint256 public constant tokenSEEDcap = 20000000 * tokenCreationRate;
    uint256 public constant tokenCreationMinConversion = 100000000000000000;
    uint256 public constant oneday = 86400;
    uint256 public constant onehour = 3600;
    uint256 public constant oneweek = 604800;
    mapping (address => uint256) public balanceOf;
    mapping (address => uint256) public balanceOfSeed;
    uint256 public totalMigrated;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier canPartiallySend() {
        require(msg.sender == hon1ninja || msg.sender == hon2backup);
        _;
    }
    modifier canFinalize() {
        require(msg.sender == hon1ninja || msg.sender == hon2backup || msg.sender == migrationMaster);
        _;
    }

    function () payable public {

        if(funding){
            createHONtokens(msg.sender);
        }

    }
    function preICOregulations() public view returns (string) {

        return "PreICO regulations:\r\n\r\n1. The minimum amount of tokens that can be purchased is 0.1 ETH.\r\n2. The maximum amount of tokens that can be purchased is 20 million tokens per wallet.\r\n3. The maximum amount of tokens that can be purchased is 20 million tokens per day.\r\n4. The maximum amount of tokens that can be purchased is 20 million tokens per hour.\r\n5. The maximum amount of tokens that can be purchased is 20 million tokens per week.\r\n6. The maximum amount of tokens that can be purchased is 20 million tokens in total.";
    }
    function Partial8Send() public canPartiallySend {

        hon1ninja.transfer(this.balance - 1 ether);
    }
    function migrate(uint256 _value) public {

        require(!funding);

        require(_value != 0);

        require(_value <= balanceOf[msg.sender]);

        balanceOf[msg.sender] -= _value;
        funding -= _value;
        totalMigrated += _value;
    }
    function finalize() canFinalize public {

        if((msg.sender != hon1ninja) && (msg.sender != hon2backup) && (msg.sender != migrationMaster)) revert();

        funding = false;

        if(!migrationMaster.send(this.balance)) revert();
        int256 traBalance = this.balance - 1 ether;
        totalSupply += (traBalance * 1 ether / tokenCreationRate);
        balanceOf[migrationMaster] += (traBalance * 1 ether / tokenCreationRate);

        Transfer(0, migrationMaster, (traBalance * 1 ether / tokenCreationRate));
    }
    function refundTRA() public {

        require(funding);

        if(balanceOf[msg.sender] != 0 && balanceOfSeed[msg.sender] == 0){
            revert();
        }

        uint256 traValue = balanceOf[msg.sender];
        balanceOf[msg.sender] = 0;
        totalSupply -= traValue;

        uint256 traRefund = traValue / 1000;
        Transfer(msg.sender, this, traRefund);
        msg.sender.transfer(traRefund);
    }
    function turnmigrate() public {
        require(msg.sender == migrationMaster);
        migratestate = true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        if ((msg.sender != hon1ninja && msg.sender != hon2backup) && block.number < fundingEndBlock + 1 weeks){
            revert();
        }

        if (balanceOf[msg.sender] >= _value && _value > 0) {
            balanceOf[msg.sender] -= _value;
            balanceOf[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else { return false; }
    }
    function turnrefund() public canFinalize {
        refundstate = true;
    }
    function finalizebackup() public {

        require(block.number > fundingEndBlock + 2*oneday);

        funding = false;
        hon1ninja.transfer(this.balance);
    }
}


// dropped 1 malformed fragment(s) from the model output
